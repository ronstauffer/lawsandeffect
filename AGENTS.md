# AGENTS.md

Guidance for AI coding agents working on this repository.

## Project

**Laws & Effects** is a curated reference website — a centralized directory of mental models, systemic rules, and psychological quirks. It is a play on "cause and effect": mapping the hidden rules of systems and the quirks of human nature.

## Architecture

- `index.html` is the directory and `books.html` is the book list. Both are static, mobile-responsive pages with **no build step, no dependencies, and no frameworks**. Keep it that way unless the owner explicitly requests a migration. `books.html` repeats the same color tokens, type, and header as `index.html`; change colors only in both places, via the tokens.
- All entries live in the `ENTRIES` array inside `index.html` (search for `var ENTRIES`). Each entry has five required fields and one optional field:
  - `title` (string) — large bold card title. Use the most authoritative name. Nicknames, shorthand, and colloquial names go in `aka`, not the title.
  - `type` (string) — one of: `Law`, `Effect`, `Principles`, `Concept`, `Paradox`
  - `domain` (string) — one of: `Mind & Behavior`, `Systems & Tech`, `Politics & Society`, `Science & Physics`, `Media & Society`, `Philosophy & Logic`
  - `definition` (string) — concise 1–2 sentence definition
  - `source` (string) — trusted external URL opened in a new tab by the "Authoritative Source" button
  - `aka` (optional array of strings) — other names for the same entry. Rendered under the title as “Sometimes known as: X, Y” and included in search.
- Books live in the `BOOKS` array in `books.js`, which both pages load, so there is one source of truth. Each book has `title`, `author`, `year`, a one-sentence `note` on why it matters, an optional `link` (publisher, Wikipedia, or Open Library), and `entries` (the entry titles it relates to). Essays, speeches, and papers are not books. Add a book only when it originated the concept, or is the canonical book-length treatment, and the title, author, and year have been checked.
- Each card has a stable id, `entry-` plus `slugify(title)` from `books.js`. Each book has `book-` plus that same slug. An entry with related books shows a “Further reading” list linking to those ids on `books.html`.
- Filtering model: a fixed header holds a real-time fuzzy search input plus two filter axes (Type and Domain). Search and both filters combine. Search matches title, aka, definition, type, and domain. The fuzzy match is substring-first, then subsequence.

## Conventions

- **Adding an entry:** append to the `ENTRIES` array keeping alphabetical order by title (apostrophes are ignored, so “Occam's Razor” precedes “O'Sullivan's Laws”); use the exact `type` and `domain` strings above so filters and tag colors continue to work; keep definitions to 1–2 sentences; put nicknames in `aka` rather than the title; link a genuinely authoritative source (encyclopedia, primary paper, or the originator's own writing). If a verified book belongs with the entry, add it to `BOOKS` in `books.js` instead of inventing a second list.
- **Style tokens** are CSS custom properties in `:root` (`--ink`, `--accent`, `--law`, `--effect`, `--principles`, `--concept`, `--paradox`, etc.) and the `.tag.type[data-type=...]` and `.tag.domain[data-domain=...]` rules. Change colors only via these tokens. All color pairs must maintain WCAG 2.2 AA contrast (4.5:1) — the current palette passes; re-verify before changing any color. The Paradox tag is white text on `--paradox` (`#92400E`).
- **Accessibility is not optional:** preserve the skip link, `aria-pressed` filter buttons, `aria-live` result counter, labeled search input, visible focus styles, and new-tab links with `rel="noopener noreferrer"`.

## Definition of done

1. `index.html` and `books.html` open directly in a browser with zero console errors.
2. Search + both filter axes still work and combine correctly, and search includes `aka`.
3. Further reading links and the book-to-entry anchors land on the matching item.
4. No color contrast regressions (WCAG AA).
5. Commit messages are short, imperative, and describe the user-visible change.

## Colophon

This project keeps COLOPHON.md at the root: a short, honest record of which
tools and models built it, where they ran, and who directed and reviewed it.

- Update COLOPHON.md in the same commit or pull request as your work, only when
  the tool, model, model setting, or computer changes, a new phase starts, you
  review another tool's work, or before a release. Most PRs leave it alone.
- Never hold up a commit for it. Match the file's style and timezone, put new
  rows at the top of Builder history, and combine same-day rows per builder.
- Write Unknown instead of guessing. Record exact model, setting, mode, and
  source (shown by the tool, configured, or self-reported). Never cite a commit
  hash that doesn't exist yet.
- Keep secrets, private links, computer names, usernames, and local paths out.
- If you can't edit COLOPHON.md, end your reply with a Colophon note (tool,
  model/setting + source, mode, surface, times + timezone, work done, files).
