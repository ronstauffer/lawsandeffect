# Laws & Effects

A curated reference website: a centralized directory of mental models, systemic rules, and psychological quirks. A play on "cause and effect" — mapping the hidden rules of systems and the quirks of human nature.

## Features

- Single-page, mobile-responsive **micro-card grid** with dual-axis filtering — zero page reloads.
- Real-time fuzzy search in a fixed header.
- **Type axis:** Laws, Effects, Principles, Concepts, Paradoxes.
- **Domain axis:** Mind & Behavior, Systems & Tech, Politics & Society, Science & Physics, Media & Society, Philosophy & Logic.
- Each card: color-coded #Type and #Domain tags → bold title → optional “Sometimes known as” line → concise definition → further reading, when a book is linked → "Authoritative Source →" external link.
- A Books page (`books.html`) lists the books behind the entries and links back to each card.
- WCAG 2.2 AA: all color pairs verified for contrast, skip link, visible focus rings, aria-live result count, labeled controls.

## Running

Open `index.html` or `books.html` in a browser. There is no build step and no dependencies. Book data for both pages lives in `books.js`.

## Editing

The entry database is the `ENTRIES` array inside `index.html`. The book list is the `BOOKS` array in `books.js`. See `AGENTS.md` for content and styling conventions (including `aka`, how to add entries and books, and the WCAG requirements).

<a href="https://colophon.md/timeline?repo=ronstauffer/lawsandeffect"><picture><source media="(prefers-color-scheme: dark)" srcset="https://colophon.md/svg/ronstauffer/lawsandeffect?theme=dark"><source media="(prefers-color-scheme: light)" srcset="https://colophon.md/svg/ronstauffer/lawsandeffect"><img alt="Timeline of how Laws &amp; Effects was made" src="https://colophon.md/svg/ronstauffer/lawsandeffect"></picture></a>
