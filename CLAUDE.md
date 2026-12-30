See [project-conventions.md](../project-conventions.md) for the docs/versioning standards that apply to this project (README, CHANGELOG, RELEASE-CHECKLIST, superpowers/), **except TODO.md and the Python-specific parts — see below.**

## Repo-specific override: GitHub Issues, no docs/TODO.md

New features, enhancements, and bug reports are tracked as [GitHub Issues](https://github.com/Syxball/haven/issues) on `Syxball/haven` (labels: `feature`, `enhancement`, `bug`). The `RELEASE-CHECKLIST.md` convention (noting completed work in Section 1 at release time) still applies.

## HTML adaptation

This is a single-file static web page (no build step, no server), not a Python project, so the Python-specific parts of project-conventions.md (`src/`, `run.sh`/`test.sh`, venv paths, `tests/` layout) don't apply.

```
haven/
├── haven.html      # the whole app: HTML, CSS and JS inline, no dependencies
├── docs/           # CHANGELOG, DOCUMENTATION, RELEASE-CHECKLIST, completed/, superpowers/, images/
├── scripts/        # screenshot.py: regenerates docs/images/ from a headless Firefox (dev-only, not part of the app)
├── README.md
└── .gitignore      # keeps personal config exports (startpage-config*.json) out of the repo
```

- Run: open `haven.html` in a browser. No install, no server.
- Keep it dependency-free: no CDN scripts, fonts or network calls.
- Testing is manual (see `docs/RELEASE-CHECKLIST.md`). There is no automated suite, so Section 3 of the checklist is marked N/A.
- Bump the version in `README.md` (version history table), `docs/CHANGELOG.md`, **and** the `APP_VERSION` constant near the top of `haven.html`'s script (shown in Settings as "haven vX.Y.Z") together whenever changes are committed. `APP_VERSION` has fallen out of sync with README/CHANGELOG before (missed for v1.3.0 and initially for v1.4.0) — check it every time, don't assume it was bumped already.

## Personal data stays out of the repo

- The user's tiles and settings live in the browser's localStorage (`startpage.config.v1`) and in exported JSON files (`startpage-config*.json`, gitignored). Never commit a real config.
- The sample tiles in `DEFAULT()` inside `haven.html` are placeholders only; keep them generic.
- The JSON config has a `version` field (currently `1`). Keep import backward compatible with older exports.

## Notes for future work

- If `haven.html` grows large, split CSS and JS into separate files rather than bolting on more (workspace rule: keep files small).
- Features Firefox lacks (File System Access API autosave) are optional extras; core features must work in Firefox, which is the user's main browser.
- `docs/images/` screenshots were captured headlessly via `scripts/screenshot.py` (Selenium + geckodriver driving Firefox, seeded with `scripts/dummy-config.json` — a generic sample board, no real data). Re-run it after a UI change that should show up in the docs, rather than hand-editing the PNGs. One-time setup: `brew install geckodriver` and `pip3 install selenium`. `let`/`const` top-level page variables (like `cfg`) aren't reachable from Selenium's injected scripts, only `window`-level functions are — the script works around this by seeding `localStorage` directly and reloading, rather than poking page state in place.
