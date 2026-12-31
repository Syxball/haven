# haven

A local, self-contained startup page / dashboard; a single `haven.html` you open in your browser. Groups of bookmarks as tiles, fully customisable, with settings saved as JSON so they move easily between machines.

For the full user guide and architecture overview, see [docs/DOCUMENTATION.md](docs/DOCUMENTATION.md).

## Key Features

- Single file, no server, no build, no dependencies
- Groups (categories) in bordered boxes: drag to move anywhere, resize both ways, tiles wrap inside
- Tiles with emoji, image URL or favicon icons; configurable icon size (default 20px)
- Lock icon: add, edit, delete, rename, clone and export tiles/groups/tabs anytime (locked or not); the lock itself only gates moving, resizing and reordering
- To-do cards: a checklist board item (like a group), with done items auto-hiding and auto-deleting after configurable timers
- Snippets shelf: saved copy-text snippets, pinnable to the board as a linked copy tile that stays in sync with the shelf
- Right-click "Move to…" moves a tile (or a whole group, with its tiles) to another tab, not just within the current one
- Scratchpad: editable entries, plus Ctrl/Cmd+V on the board to bulk-add pasted links (one per line) in one go
- Search bar with a choice of search engine; known-app/brand/AI/tech/language icon picker for tiles; press "/" from anywhere to focus it; editable keyword shortcuts (e.g. "imdb inception") to jump straight to a site instead
- Themes: Dark, Light, Catppuccin Mocha
- Settings stored in the browser and exportable/importable as JSON
- Safety nets: 30 rolling automatic backups, backup reminder every N days, optional autosave file (Chromium browsers only)
- Privacy: automatic favicon lookup for unset tile icons is off by default, since it would otherwise ping every tile's site on each page load

## Documents

| Document | Purpose |
|----------|---------|
| [docs/DOCUMENTATION.md](docs/DOCUMENTATION.md) | User-facing guide and architecture overview |
| [docs/CHANGELOG.md](docs/CHANGELOG.md) | Version history |
| [docs/RELEASE-CHECKLIST.md](docs/RELEASE-CHECKLIST.md) | Current release checklist |
| [CLAUDE.md](CLAUDE.md) | Project conventions for this HTML project |

Open features, bugs and improvements are tracked as [GitHub Issues](https://github.com/Syxball/haven/issues), not a TODO.md.

## Contributing

This is a personal project and pull requests aren't accepted — they're closed automatically. Feel free to fork it and go your own direction; issues and ideas are still welcome.

## Getting Started

There's nothing to install — it's one HTML file. Get a copy, then open it in a browser.

**Option A: Download ZIP (no git required)**

1. On the [repo's GitHub page](https://github.com/Syxball/haven), click the green **Code** button, then **Download ZIP**.
2. Unzip it (double-click the `.zip` on macOS/Windows; `unzip haven-main.zip` on Linux).
3. Open `haven.html`:
   - **macOS:** double-click it, or from Terminal: `open haven.html`
   - **Windows:** double-click it, or from Command Prompt: `start haven.html`
   - **Linux:** double-click it, or from a terminal: `xdg-open haven.html`

**Option B: Clone with git**

```
git clone https://github.com/Syxball/haven.git
cd haven
open haven.html      # macOS — use `start haven.html` on Windows, `xdg-open haven.html` on Linux
```

Cloning also makes it easy to pull future updates with `git pull`.

**After opening it:** set it as your browser's homepage/new-tab page if you'd like it to greet you every time. Your tiles and settings save automatically in that browser (no account, no server); use Settings > Export JSON any time you want a backup or to move them to another machine. Personal config exports are gitignored, so they never get committed by accident.

## Version History

| Version | Date | Author | Notes |
|---------|------|--------|-------|
| 0.1.0 | 2026-12-17 | Stephen | Initial release: tiles, movable/resizable groups, themes, JSON export/import, backups |
| 1.0.0 | 2026-12-21 | Stephen | Version bumped to 1.0.0 as part of renaming the project (and its GitHub repo) from html-startup-page to Haven; no functional changes |
| 1.1.0 | 2026-12-25 | Stephen | Automatic favicon lookup off by default; security hardening (CSP, credential stripping, import size/icon checks); replace Edit button with a lock icon that gates structural changes only; right-click menus for tiles/groups/tabs/canvas; new to-do cards and Snippets shelf board items |
| 1.2.0 | 2026-12-26 | Stephen | Right-click "Move to…"/"Move to tab…" across tabs; Scratchpad gets inline editing and Ctrl/Cmd+V bulk-add; Known-app picker sorts alphabetically; Snippets gets a count badge with Settings toggles for both badges; "/" focuses the search bar; fixes for inconsistent tile shapes and a to-do-dropping tab import bug |
| 1.3.0 | 2026-12-27 | Stephen | Search bar: editable keyword-triggered shortcuts (e.g. "imdb inception") that jump straight to a site instead of the default search engine, with a live "Going to…" hint; Settings manages shortcuts via a picker dropdown |
| 1.4.0 | 2026-12-28 | Stephen | "Review changes" dialog before Import JSON/Restore commits; optional Notes field on tiles (hover tooltip); live-refresh across open tabs/windows when another one saves |
| 1.5.0 | 2026-12-30 | Stephen | Snippets and copy tiles support `{{name}}` variables, prompted for with a live preview before copying; `{{date}}`/`{{today}}`/`{{time}}`/`{{now}}` fill in from the clock automatically |
| 1.5.1 | 2026-12-31 | Stephen | Known-app icon picker gets a new "AI" group (16 AI companies/tools) |

_Full change history in [CHANGELOG.md](docs/CHANGELOG.md)._

## License

MIT — see [LICENSE](LICENSE).
