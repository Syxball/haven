# haven

A local, self-contained startup page / dashboard in the spirit of Homarr: a single `haven.html` you open in your browser. Groups of bookmarks as tiles, fully customisable, with settings saved as JSON so they move easily between machines.

## Key Features

- Single file, no server, no build, no dependencies
- Groups (categories) in bordered boxes: drag to move anywhere, resize both ways, tiles wrap inside
- Tiles with emoji, image URL or favicon icons; configurable icon size (default 20px)
- Lock icon: add, edit, delete, rename, clone and export tiles/groups/tabs anytime (locked or not); the lock itself only gates moving, resizing and reordering
- To-do cards: a checklist board item (like a group), with done items auto-hiding and auto-deleting after configurable timers
- Snippets shelf: saved copy-text snippets, pinnable to the board as a linked copy tile that stays in sync with the shelf
- Right-click "Move to…" moves a tile (or a whole group, with its tiles) to another tab, not just within the current one
- Scratchpad: editable entries, plus Ctrl/Cmd+V on the board to bulk-add pasted links (one per line) in one go
- Search bar with a choice of search engine; known-app/brand/tech/language icon picker for tiles; press "/" from anywhere to focus it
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

## Running

Open `haven.html` in a browser (and set it as your homepage if you like). Your tiles and settings are saved in that browser; use Settings > Export JSON to move them elsewhere. Personal config exports are gitignored.

## Version History

| Version | Date | Author | Notes |
|---------|------|--------|-------|
| 0.1.0 | 2026-12-17 | Stephen | Initial release: tiles, movable/resizable groups, themes, JSON export/import, backups |
| 0.1.1 | 2026-12-17 | Stephen | Add default favicon for the page's own browser tab |
| 0.2.0 | 2026-12-17 | Stephen | Smarter tile-icon fallback chain; known-app icon picker in the tile editor |
| 0.3.0 | 2026-12-19 | Stephen | Scratchpad for holding links separate from groups: add/remove/reorder, promote to a tile, included in JSON export/import |
| 0.3.1 | 2026-12-19 | Stephen | Add a setting to open search bar results in a new tab, independent of the tiles' new-tab setting |
| 0.4.0 | 2026-12-19 | Stephen | Multiple tabs/pages (e.g. Work, Personal, School), each with its own groups and layout; old single-page configs auto-migrate into one "Home" tab |
| 0.5.0 | 2026-12-19 | Stephen | Standalone tiles outside any group: freely positioned, drag in/out of groups, collision-avoiding placement, arrow-key nudging, dotted alignment grid in edit mode |
| 0.6.0 | 2026-12-19 | Stephen | Reworked header (tabs/search/buttons in one row with a divider), tab clone/drag-reorder, "+ Add link" without edit mode, scratchpad "Add to Board" + keep-after-add setting + count badge, group picker in the tile dialog, safer group deletion, removed the clock |
| 0.6.1 | 2026-12-20 | Stephen | Security: only http(s) URLs can ever be navigated to or saved (tiles, scratchpad, search engine, JSON import); move Settings' "Reset" to its own labeled "Reset to defaults" section at the bottom |
| 0.6.2 | 2026-12-20 | Stephen | Security: strip `__proto__`/`constructor`/`prototype` keys when parsing stored config, backups, or an imported JSON file, so a crafted file can't pollute the merged config's prototype |
| 0.7.0 | 2026-12-20 | Stephen | Expand the "Known app" icon picker with Companies & brands, Technology and Languages groups (40+ new verified icons) alongside the existing Self-hosted apps group, shown as optgroups |
| 0.8.0 | 2026-12-20 | Stephen | Clone a single tile or a whole group (not just tabs); export a single tab or group as its own JSON file and import it back in (auto-detected alongside full-config import) |
| 0.9.0 | 2026-12-20 | Stephen | Right-click a tile for a quick menu: Open in new tab, Copy link, Duplicate always available; Edit and Delete added when in edit mode |
| 0.10.0 | 2026-12-20 | Stephen | New tile type: "Copy text" tiles copy a stored value (IP, command, snippet) to the clipboard on click instead of navigating; switch between Link/Copy text in the tile dialog |
| 1.0.0 | 2026-12-21 | Stephen | Version bumped to 1.0.0 as part of renaming the project (and its GitHub repo) from html-startup-page to Haven; no functional changes |
| 1.1.0 | 2026-12-25 | Stephen | Automatic favicon lookup for tiles without an icon is now off by default (new Settings toggle to turn it back on) — fixes a privacy leak where every page load pinged every bookmarked site |
| 1.2.0 | 2026-12-25 | Stephen | Replace the Edit button with a lock icon; content actions (add/edit/delete/clone/rename/export) now work whether locked or not, and unlocking is reserved for moving, resizing and reordering |
| 1.3.0 | 2026-12-25 | Stephen | New board item type: to-do cards (checklist, auto-hide/auto-delete done items). New Snippets shelf: saved copy-text snippets that can be pinned to the board as a linked, always-in-sync copy tile |
| 1.4.0 | 2026-12-26 | Stephen | Right-click "Move to…" on a tile (destination tab + group/standalone) and "Move to tab…" on a group (whole group with its tiles) — closes out the right-click menu coverage work |
| 1.5.0 | 2026-12-26 | Stephen | Scratchpad: edit a row's name/URL in place; Ctrl/Cmd+V on the board bulk-adds pasted links (one per line) as scratchpad entries |
| 1.6.0 | 2026-12-26 | Stephen | Snippets button gets a count badge; Settings can show/hide the Scratchpad and Snippets header badges independently |
| 1.7.0 | 2026-12-26 | Stephen | Press "/" from anywhere on the board to focus the search bar, with a small on-screen hint |

_Full change history in [CHANGELOG.md](docs/CHANGELOG.md)._
