"""Validate the working copies of tracked files. Run from the repo root with Chrome and Node.js.

    python3 -m venv .venv
    .venv/bin/python -m pip install -r scripts/requirements.txt
    .venv/bin/python scripts/validate.py
"""

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import html5lib
from playwright.sync_api import Error, sync_playwright

PRIVATE_FILE = re.compile(
    r"(^|/)(\.env(?:\..*)?|\.DS_Store|id_(rsa|ed25519)|credentials\.json|\.npmrc|"
    r"(?:audit|internal|private|notes?|secrets?)(?:[-_. ].*)?\.(?:md|txt)|.*\.(?:pem|key|p12))$",
    re.I,
)
# Report locations only, never the matched values or browser exception text.
PRIVATE_TEXT = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:gh[pousr]_|github_pat_|sk-proj-)[\w-]{20,}|"
    r"\bAKIA[A-Z0-9]{16}\b|https?://(?:app|3)\.basecamp\.com/|"
    r"/(?:Users|home)/[^/\s]+/|"
    r"(?i:\b(?:password|api[_-]?key|access[_-]?token|secret)['\"]?\s*[:=]\s*['\"]?[\w./+-]{8,})"
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_files():
    tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    files = {name for name in tracked if name}
    for name in sorted(files):
        path = Path(name)
        require(not PRIVATE_FILE.search(name), f"{name}: private or local file")
        require(not path.is_symlink() and path.is_file(), f"{name}: expected a regular file")
        data = path.read_bytes()
        if b"\0" in data:
            require(path.suffix not in {".html", ".js", ".mjs", ".json"}, f"{name}: null byte")
            continue
        text = data.decode()
        for number, line in enumerate(text.splitlines(), 1):
            if PRIVATE_TEXT.search(line):
                raise SystemExit(f"{name}:{number}: possible credential or private link")
            if line.startswith(("<<<<<<< ", ">>>>>>> ")):
                raise SystemExit(f"{name}:{number}: unresolved conflict")
        if name.endswith(".json"):
            check_json(text, name)
        if name.endswith((".js", ".mjs")):
            result = subprocess.run(["node", "--check", "--", name], capture_output=True)
            require(not result.returncode, f"{name}: invalid JavaScript")
        if name.endswith(".html"):
            parser = html5lib.HTMLParser(namespaceHTMLElements=False)
            document = parser.parse(text)
            if parser.errors:
                (line, col), code, _ = parser.errors[0]
                raise SystemExit(f"{name}:{line}:{col}: HTML error ({code})")
            for script in document.iter("script"):
                if script.get("type", "").split(";")[0].strip().lower().endswith("json"):
                    check_json(script.text or "", name)
    return files


def check_json(text, name):
    def reject_constant(_):
        raise ValueError

    try:
        json.loads(text, parse_constant=reject_constant)
    except ValueError:
        raise SystemExit(f"{name}: invalid JSON") from None


def slug(text):
    # Use the same normalization for titles, search aliases and fragment IDs.
    text = unicodedata.normalize("NFD", text).lower()
    text = re.sub(r"[\u0300-\u036f'’]", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def nonempty(value):
    return isinstance(value, str) and value.strip()


def check_records(records, kind, fields, optional):
    require(isinstance(records, list) and records, f"Missing or empty {kind} data")
    seen = {}
    for i, row in enumerate(records, 1):
        where = f"{kind} #{i}"
        require(isinstance(row, dict) and row.keys() <= fields | optional, f"{where}: invalid fields")
        for key in fields:
            require(nonempty(row.get(key)), f"{where}: missing or invalid {key}")
        aliases = row.get("aka", [])
        require(isinstance(aliases, list), f"{where}: expected an alias list")
        for value in [row["title"], *aliases]:
            require(nonempty(value) and slug(value), f"{where}: invalid title or alias")
            key = slug(value)
            require(key not in seen, f"{where}: duplicate slug or alias (also in {seen.get(key)})")
            seen[key] = where
        url = row.get("source", row.get("link"))
        if url is not None or "link" in row:
            require(nonempty(url) and not re.search(r"\s", url), f"{where}: invalid URL")
            parsed = urlsplit(url)
            require(parsed.scheme in ("http", "https") and parsed.hostname, f"{where}: invalid URL")


def check_catalog(entries, books, pages):
    check_records(entries, "entry", {"title", "type", "domain", "definition", "source"}, {"aka"})
    titles = set()
    for i, entry in enumerate(entries, 1):
        require(entry["type"] in {"Law", "Effect", "Principles", "Concept", "Paradox"},
                f"entry #{i}: unknown type")
        require(entry["domain"] in {"Mind & Behavior", "Systems & Tech", "Politics & Society",
                                    "Science & Physics", "Media & Society", "Philosophy & Logic"},
                f"entry #{i}: unknown domain")
        titles.add(entry["title"])

    index = pages["index.html"]
    require(index["cardCount"] == len(entries), "Entry count does not match rendered cards")
    if "books.html" not in pages:
        return
    check_records(books, "book", {"title", "author", "note"}, {"entries", "year", "link"})
    require(set(index["cards"]) == {"entry-" + slug(t) for t in titles}, "Incorrect entry IDs")
    listings = pages["books.html"]["books"]
    require(set(listings) == {"book-" + slug(b["title"]) for b in books}, "Incorrect book IDs")
    expected = {key: set() for key in index["cards"]}
    for i, book in enumerate(books, 1):
        year, related = book.get("year"), book.get("entries")
        require(type(year) is int and year > 0, f"book #{i}: invalid year")
        require(isinstance(related, list) and related and all(nonempty(t) for t in related)
                and len(set(related)) == len(related), f"book #{i}: invalid related entries")
        book_id = "book-" + slug(book["title"])
        require(set(related) <= titles, f"book #{i}: unknown entry")
        entry_ids = {"entry-" + slug(t) for t in related}
        require(set(listings[book_id]) == entry_ids, f"book #{i}: incorrect related links")
        for entry_id in entry_ids:
            expected[entry_id].add(book_id)
    for key, targets in expected.items():
        require(set(index["cards"][key]) == targets, f"{key}: incorrect further reading links")


def local_path(url):
    path = unquote(urlsplit(url).path, errors="strict").removeprefix("/")
    return path + "index.html" if not path or path.endswith("/") else path


def render(files, origin):
    # Intercept requests before they hit the network. Only serve tracked files.
    def serve(route):
        url = route.request.url
        name = local_path(url)
        if url.startswith(origin) and name in files:
            route.fulfill(path=name)
        else:
            route.abort()

    pages = {}
    entries = books = None
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", chromium_sandbox=True)
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            page = browser.new_page(service_workers="block")
            page.route("**/*", serve)
            errors = []
            page.on("pageerror", lambda error: errors.append(error))
            page.on("console", lambda msg: errors.append(msg) if msg.type == "error" else None)
            page.goto(origin + quote(name))
            require(not errors, f"{name}: browser error during page load")
            if name == "index.html":
                entries = page.evaluate("window.ENTRIES")
            if name == "books.html":
                books = page.evaluate("window.BOOKS")
            pages[name] = page.evaluate("""() => {
                const all = selector => Array.from(document.querySelectorAll(selector));
                const targets = (selector, links) => Object.fromEntries(all(selector).map(el => [
                    el.id, Array.from(el.querySelectorAll(links), a => a.hash.slice(1))
                ]));
                return {
                    ids: all('[id]').map(el => el.id),
                    urls: all('[href], [src]').map(el => el.href || el.src),
                    cardCount: all('.card').length,
                    cards: targets('.card[id]', '.further-list a'),
                    books: targets('.book[id]', '.related-list a')
                };
            }""")
            page.close()
        browser.close()
    return pages, entries, books


def check_links(files, pages, host):
    count = 0
    for name, page in pages.items():
        ids = page["ids"]
        require(len(set(ids)) == len(ids) and all(ids), f"{name}: duplicate or empty ID")
        for i, url in enumerate(page["urls"], 1):
            where = f"{name}: link #{i}"
            parsed = urlsplit(url)
            require(parsed.scheme in {"http", "https", "data", "mailto", "tel"}, f"{where}: invalid URL")
            if parsed.hostname not in {host, "www." + host}:
                continue
            count += 1
            path = local_path(url)
            require(path in files, f"{where}: missing file ({path})")
            require(not re.search(r"%(?![0-9a-fA-F]{2})", parsed.fragment), f"{where}: malformed fragment")
            if parsed.fragment and path in pages:
                fragment = unquote(parsed.fragment, errors="strict")
                require(fragment in pages[path]["ids"], f"{where}: missing target in {path}")
    return count


def main():
    files = check_files()
    require("index.html" in files, "Missing index.html")
    require(("books.js" in files) == ("books.html" in files), "Expected both books.js and books.html")
    host = Path("CNAME").read_text().strip().lower()
    pages, entries, books = render(files, "https://" + host + "/")
    count = check_links(files, pages, host)
    check_catalog(entries, books, pages)
    aliases = sum(len(row.get("aka", [])) for row in entries)
    print(f"Passed: {len(files)} files, {len(pages)} pages, {len(entries)} entries, "
          f"{aliases} aliases, {len(books or [])} books, {count} internal links.")


if __name__ == "__main__":
    try:
        main()
    except (Error, OSError, ValueError) as error:
        sys.exit(f"Validation failed ({type(error).__name__}). Check files and local tools.")
