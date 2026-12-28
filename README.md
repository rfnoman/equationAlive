# Equation Alive interactive site: how to make a page

The same system as Schematic Alive's site: each page lays out the pieces of one video's idea in a tray; the visitor drags them into place, presses **Run**, and the drawing animates **in sync with the narrated YouTube Short** embedded beside it. Full how-to: the `equation-alive-site` skill and Schematic Alive's README (`../../how things work/site/README.md`, page anatomy, data sources, testing).

- `site_data.py`: everything about this site (name, domain, channel, nouns, filter groups `CATEGORIES`, each page's group `CATEGORY`, each video's publish time `RELEASES`, GMT+6).
- `landing.py` + `assets/game.css`: this site's own look and home page (the game's start screen). The shared builder uses them when they exist.
- `play/`: the game, written by `zsh game/build.sh --public`. Don't edit by hand.
- `seo.py`: search descriptions (`DESC`) and long-video links (`LONG`, `FULL`).
- Shared kit, identical on all three sites, don't edit here alone: `build_index.py`, `assets/engine.js`, `assets/style.css`, `assets/home.css`, `assets/catalog.js`.
- `python3 build_index.py` writes `index.html`, the nav on every page, `sitemap.xml`, `robots.txt`, each page's search block, `og.jpg` share images and `worker.js` (keeps a page closed until its video's release time). Don't edit those by hand.
- Brand (game look, 2026-12-28): `assets/logo.png` (the channel's profile picture, 128 px), `assets/logo-game.png` (the game's `logo-8bit.png`), `assets/og-home.jpg` (share picture, cut from `brand/equation-alive-banner-v2.png`; `build_index.py` only makes one if it is missing).
- Local server: `python3 -m http.server 8643 --directory site`.
- Deploy: GitHub `rfnoman/equationAlive` → Cloudflare Worker "equationalive" → equationalive.com and www (live since 2026-12-29; every push to `main` deploys).
