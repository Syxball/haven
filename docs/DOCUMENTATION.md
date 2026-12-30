# haven - Documentation

## Overview

A local startup page: one `haven.html` that shows your bookmarks as tiles inside movable, resizable group boxes, with a clock and search bar. No server or install needed. Open the file in a browser.

Here's the board — a few groups of tiles and a to-do card, Dark theme:

![Board, Dark theme](images/board-dark.png)

<details>
<summary>Light and Catppuccin Mocha themes</summary>

![Board, Light theme](images/board-light.png)
![Board, Catppuccin Mocha theme](images/board-mocha.png)

</details>

## Feature Guide

- **Search bar:** press "/" from anywhere on the board (not while typing in a field or a dialog is open) to jump focus there; a small "/" hint shows on the right side of the box when it's empty and unfocused. **Search shortcuts** (Settings, seeded with `imdb` and `wiki`): type a shortcut's keyword as the first word (e.g. "imdb inception") to jump straight to that site instead of your default search engine; a "Going to <keyword>" hint appears under the box as soon as the keyword matches. Typing the keyword alone with nothing after it goes to that site's base search page. Anything that doesn't match a keyword falls back to your default engine as before. Manage shortcuts from Settings via a dropdown — pick a keyword to see its URL prefix with Edit/Delete buttons, or add a new keyword + URL prefix pair (e.g. `https://www.imdb.com/find/?q=`) that the rest of what you typed is appended to.
- **Lock icon (next to Settings):** locked (default) is normal use. Content actions — add, edit, delete, clone, rename, export — work either way. Unlocking is only needed for moving, resizing or reordering things.
- **Tiles:** right-click anywhere in a group, or the empty board, to add a tile. Icon can be an emoji, an image URL, or blank to fall back to the first letter — or, with automatic favicon lookup turned on, the site's own favicon (see Privacy below). Notes (optional, in the tile dialog) show as a hover tooltip — for reference text like a device model or admin login hint, not an action. Right-click a tile itself for Edit/Delete/Duplicate/"Move to…" (plus Open in new tab, Copy link) regardless of lock state — that's the only way to edit/delete a tile. "Move to…" picks a destination tab and, within it, a group or standalone — works across tabs, not just within the current one.
- **Groups:** right-click anywhere in a group (its heading or its empty space) for its menu: Add tile, Rename, Clone, Export, Delete work locked or unlocked; Move up/down and "Auto size" only appear while unlocked; "Move to tab…" (only shown with 2+ tabs) moves the whole group, with its tiles, to another tab. Right-click the empty board for "Add group" to add a new one.
- **Empty board space:** right-click anywhere outside a group (the open canvas) for Add tile (standalone), Add group, Add to-do card, or Add snippet — these were previously separate buttons at the bottom of the board, now reached only via this menu.
- **Tabs:** right-click a tab for Rename, Clone tab, Export tab as JSON, Delete tab — works locked or unlocked. Left-click still switches to that tab; drag to reorder while unlocked.
- **To-do cards:** a board item like a group (see the "Maintenance" card in the screenshot above) — right-click the empty canvas for "Add to-do card" to add one. It resizes/drags like a group while unlocked. Right-click the card for Add item, Clear done, Rename, Clone, Export, Delete (plus Move up/down and Auto size while unlocked). Click an item's checkbox to tick it off; right-click an item for Edit/Delete. Done items hide after Settings' "hide done items" timer and are deleted for good after the "delete done items" timer (both configurable, 0 = never).

### Snippets

A global shelf (header button, with a count badge) of saved copy-text snippets, independent of any tab. Click an entry to copy it. "Pin to board" drops a one-click copy tile for it onto the current board; editing the text from either the tile's Edit dialog or the shelf updates both, since they're the same underlying entry. Right-click the empty canvas or inside a group for "Add snippet" to create one and pin it in that spot in one step. Deleting a shelf entry that's pinned somewhere turns those tiles into independent (no-longer-synced) copy tiles instead of breaking them.

Snippet and copy-tile text can also hold `{{name}}` variables — clicking one prompts for a value per name, with a live preview of the result, before copying (the same name typed twice, case-insensitive, fills from one input). `{{date}}`, `{{today}}`, `{{time}}` and `{{now}}` fill in from the clock automatically instead, with no prompt — see the "Backup note" example below. Text with no `{{}}` at all still copies straight to the clipboard, same as always. This applies everywhere copy-text is copied: the shelf, a pinned snippet tile, and a plain copy tile alike.

![Snippets shelf](images/snippets.png)

- **Move groups:** unlock, then drag a group by its heading. Positions snap to a 10px grid.
- **Resize groups:** unlock, then drag the corner handle at the bottom-right of a group. Narrow a group to get columns of tiles (for example 2 across by 3 down).
- **Reorder tiles:** unlock, then drag tiles within a group or onto another group.

### Scratchpad

A header button (with a count badge) for a holding area of links separate from any tab or group — add one via its form, drag rows to reorder, "Add to Board" promotes one to a tile on the current tab (kept in the scratchpad afterwards only if "Keep links in scratchpad after adding to board" is on in Settings), "Edit" changes a row's name/URL in place, "×" removes it. Ctrl/Cmd+V anywhere on the board (not while a text field or dialog has focus) bulk-adds every pasted line as a scratchpad entry — invalid (non-http/https) lines are skipped.

![Scratchpad](images/scratchpad.png)

### Settings

Search engine, theme (Dark, Light, Catppuccin Mocha), icon size, backup reminder interval, open links in a new tab, automatic favicon lookup for tiles without an icon (off by default — see Privacy below), to-do cards' hide-done-after-N-minutes and delete-done-after-N-days timers, show/hide the Scratchpad and Snippets header count badges independently (both on by default), Export/Import JSON, automatic backups and restore, and (Chrome/Edge/Arc only) the autosave file link. Shows the project name and current version at the bottom.

![Settings](images/settings.png)

- **Saving:** everything is saved in the browser (localStorage) after each change. If this page is open in more than one tab/window, a save in one refreshes the board in the others live and shows "Updated in another tab" — it won't force-close a dialog another tab has open, so saving from there afterwards still overwrites the update.
- **Export / Import JSON:** Settings > Export JSON writes `startpage-config-YYYY-MM-DD.json`; Import JSON loads one (also accepts a single exported tab or group). Use this to move your setup between machines. In Firefox the file goes to the browser's download folder (set it in Firefox Settings > General > Downloads). A file over 5 MB is rejected; an import with externally-hosted icons asks for confirmation first (see Privacy below). A full-config import (not a single tab/group) shows a "Review changes" dialog first, listing tabs/groups/tiles added, removed, changed or moved versus the current setup — Cancel leaves the current config untouched.
- **Automatic backups:** the last 30 changes are kept; restore one from Settings, which also shows the "Review changes" dialog before committing. Moves and resizes are saved but not added to this list.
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

Exported JSON contains: `version`, `engine`, `theme`, `clock`, `newtab`, `backupDays`, `iconSize`, `todoHideMin`, `todoDeleteDays`, `snippets[]` (`id`, `title`, `text`), and `tabs[]` (each with `id`, `name`, `freeLayout`, `tiles[]`, `todos[]`, `categories[]`). A category has `id`, `name`, `tiles[]`, optional `w`, `h`, `x`, `y`. A tile has `id`, `name`, `url`, `icon`, optional `notes`, or for a copy-text tile `type: 'copy'` and `text` (or `snippetId` if pinned from the Snippets shelf). A to-do card has `id`, `name`, `items[]` (each with `id`, `text`, `checked`, `doneAt`), optional `w`, `h`, `x`, `y`.

## Running

Open `haven.html` in a browser. See [CLAUDE.md](../CLAUDE.md) for project conventions.
