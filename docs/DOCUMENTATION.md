# haven - Documentation

## Overview

A local startup page: one `haven.html` that shows your bookmarks as tiles inside movable, resizable group boxes, with a clock and search bar. No server or install needed. Open the file in a browser.

## Feature Guide

- **Lock icon (next to Settings):** locked (default) is normal use. Content actions — add, edit, delete, clone, rename, export — work either way. Unlocking is only needed for moving, resizing or reordering things.
- **Tiles:** right-click anywhere in a group (or the header's "+ Add link") to add a tile — there's no separate always-visible "+ Add tile" button. Icon can be an emoji, an image URL, or blank to fall back to the first letter — or, with automatic favicon lookup turned on, the site's own favicon (see Privacy below). Right-click a tile itself for Edit/Delete/Duplicate (plus Open in new tab, Copy link) regardless of lock state — that's the only way to edit/delete a tile.
- **Groups:** right-click anywhere in a group (its heading or its empty space) for its menu: Add tile, Rename, Clone, Export, Delete work locked or unlocked; Move up/down and "Auto size" only appear while unlocked. "+ Add category" (at the bottom of the board) adds a new group either way.
- **Empty board space:** right-click anywhere outside a group (the open canvas) for Add tile (standalone) / Add group — the same as the "+ Add category" / "+ Add standalone tile" buttons at the bottom of the board.
- **Tabs:** right-click a tab for Rename, Clone tab, Export tab as JSON, Delete tab — works locked or unlocked. Left-click still switches to that tab; drag to reorder while unlocked.
- **Move groups:** unlock, then drag a group by its heading. Positions snap to a 10px grid. "Reset layout" (unlock-only) returns to the automatic wrapping layout and keeps sizes.
- **Resize groups:** unlock, then drag the corner handle at the bottom-right of a group. Narrow a group to get columns of tiles (for example 2 across by 3 down).
- **Reorder tiles:** unlock, then drag tiles within a group or onto another group.
- **Settings:** search engine, theme (Dark, Light, Catppuccin Mocha), 12 or 24 hour clock, icon size, backup reminder interval, open links in a new tab, automatic favicon lookup for tiles without an icon (off by default — see Privacy below).
- **Saving:** everything is saved in the browser (localStorage) after each change.
- **Export / Import JSON:** Settings > Export JSON writes `startpage-config-YYYY-MM-DD.json`; Import JSON loads one (also accepts a single exported tab or group). Use this to move your setup between machines. In Firefox the file goes to the browser's download folder (set it in Firefox Settings > General > Downloads). A file over 5 MB is rejected; an import with externally-hosted icons asks for confirmation first (see Privacy below).
- **Automatic backups:** the last 30 changes are kept; restore one from Settings. Moves and resizes are saved but not added to this list.
- **Backup reminder:** a "Backup due" button appears in the header after the configured number of days without an export (0 turns it off).
- **Autosave file (Chrome, Edge, Arc only):** Settings > Link file writes the config to a chosen file after every edit. Not available in Firefox or Safari.

## Privacy

Automatic favicon lookup (Settings) is off by default. When on, any tile or scratchpad link without an explicit icon makes a request to that site's own origin on every page load to fetch its favicon — which reveals you have it bookmarked just by opening this page. Turn it on only if you're fine with that trade-off; otherwise set icons explicitly (emoji, the Known-app picker, or an image URL) for the tiles you want to look nicer.

The same trade-off applies to icons that come from an import: if an imported config, tab or group sets a tile's icon to an external image URL, importing it asks for confirmation first, since that icon will load from its own site every time this page opens — regardless of the automatic-lookup setting above.

## Architecture

| Part | Responsibility |
|------|-----------------|
| `haven.html` (CSS) | Themes via CSS variables, group boxes, tile grid, dialogs |
| `haven.html` (config) | `DEFAULT()` sample config, load/save to localStorage, snapshots |
| `haven.html` (render) | Builds groups and tiles, edit mode, tile drag and drop |
| `haven.html` (layout) | Group move (pointer events) and resize (ResizeObserver) persistence |
| `haven.html` (settings) | Settings dialog, JSON export/import, backups, reminder, optional autosave file |

## Config format

Exported JSON contains: `version`, `engine`, `theme`, `clock`, `newtab`, `backupDays`, `iconSize`, `freeLayout`, and `categories[]` (each with `id`, `name`, `tiles[]`, optional `w`, `h`, `x`, `y`). Each tile has `id`, `name`, `url`, `icon`.

## Running

Open `haven.html` in a browser. See [CLAUDE.md](../CLAUDE.md) for project conventions.
