# Puzzle Garden website

Static product homepages, a playable monkey puzzle, and legal/support pages for **Puzzle Garden** at https://puzzle.kostin.app.

## Local development

No install or production build is required. Serve this directory with `python3 -m http.server 8085`, then open http://localhost:8085.

English lives at `/`; translations use `es`, `fr`, `de`, `pt-BR`, `ru`, `be`, `zh-Hans`, `ja`, `ko`, `hi`, `tr`, and `pl` directories. Existing privacy, terms, and support URLs remain unchanged.

## Editing homepages

Edit the localized copy and template in `scripts/build-homepages.py`, then run:

```sh
python3 scripts/build-homepages.py
python3 scripts/check-site.py
node --check js/puzzle.js
node scripts/test-puzzle.cjs
```

Commit the generated HTML and sitemap along with their source. Python is an authoring convenience only; hosting still serves ordinary static files. Legal/support page translations are edited directly. Regeneration refreshes their shared header language switchers while preserving all other content. Language links retain the current page type; ordinary navigation retains the URL’s locale, without storage or redirects.

`css/home.css` is isolated to the homepages. `js/puzzle.js` provides the shared 4×4 game with a 80% transparent guide (20% opacity), 50% correct-target overlap threshold, tap/keyboard placement, replay and reduced-motion support. It stores nothing and sends no analytics. The image is derived from the app’s `assets/puzzles/gameplay/monkey.webp`; the smaller WebP is used for gameplay, and JPEG for social previews.

## Verification

The Node tests cover correct/incorrect placement, the overlap threshold, duplicate placement, cancelled gestures, resize, Escape, blur, completion and replay. The Python check covers all 13 homepages, language links, metadata, JSON-LD, local resources and all 52 sitemap URLs.

Also check in a browser: desktop drag-and-drop, keyboard completion, narrow layouts, page scrolling outside draggable tiles, image-load failure/JavaScript-disabled fallback, and legal/support pages. Real touch-device testing is recommended before release.

## Publishing

Deploy this repository through its existing static hosting workflow. Keep `CNAME` set to `puzzle.kostin.app`. This change does not publish automatically. After deployment, submit `https://puzzle.kostin.app/sitemap.xml` through the owner's search-console accounts and monitor indexing there; crawler access and metadata do not guarantee rankings or AI citations.
