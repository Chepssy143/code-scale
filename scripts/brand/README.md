# Code & Scale brand files

Logo files live in `public/assets/img/brand/`:

| File | Use |
| --- | --- |
| `code-and-scale-mark.svg` | Main mark (navy tile). Site header, footer, favicon. |
| `code-and-scale-mark-1080.png` | Profile picture for Instagram, TikTok, LinkedIn, Google Business. |
| `code-and-scale-logo.svg` / `.png` | Horizontal logo on light backgrounds (documents, invoices, email signature). |
| `code-and-scale-logo-white.svg` / `.png` | Horizontal logo on dark or navy backgrounds. |
| `code-and-scale-logo-stacked.svg` / `.png` | Stacked logo for posts, slides and link previews. |
| `code-and-scale-mark-outline.svg` | Mark without the tile, for light backgrounds. |

Colours: navy `#1E4F8A`, ink `#15233A`, light blue `#8DB2E6`, white.
Type: Syne Bold (the site font).

`make_logo.py` rebuilds the SVGs: `python3 make_logo.py <Syne variable font .ttf> <output folder>` (needs `fonttools`).
