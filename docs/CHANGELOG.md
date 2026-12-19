## 0.5.0 (2026-12-19)

- Add standalone tiles: tiles no longer need to live inside a group. "+ Add standalone tile" button, or drag any tile out of a group onto open canvas
- Standalone tiles are freely positioned (drag anywhere) and drag back into a group to re-group them
- New tiles and drag-out placements land in the next open, non-overlapping spot; dropping near a group nudges a tile down just past its edge instead of letting it hide underneath
- Arrow-key nudging: a focused standalone tile moves 1px per press (10px with Shift), including right after dropping one so it can be fine-tuned immediately
- A subtle dotted alignment grid (20px spacing) appears across the canvas in edit mode to help line things up (closes #2)

## 0.4.0 (2026-12-19)

- Add multiple tabs/pages (e.g. Work, Personal, School): each tab has its own groups, tiles and free-layout state, switchable from a tab bar under the header
- Tab bar supports add, rename, delete and reorder (left/right) in edit mode
- Config format bumped to v2: `cfg.categories`/`cfg.freeLayout` moved under `cfg.tabs[].categories`/`cfg.tabs[].freeLayout`, with `cfg.activeTab` tracking the current one
- Old single-page configs (localStorage, JSON import, and automatic backups) auto-migrate into a single "Home" tab on load — no data loss, no manual steps
- Scratchpad and global settings (theme, search engine, icon size, etc.) stay shared across all tabs (closes #3)

## 0.3.1 (2026-12-19)

- Add a "Open search bar results in new tab" setting, independent of the tiles' "Open links in new tab" setting (closes #1)

## 0.3.0 (2026-12-19)

- Add a Scratchpad: a header button opens a dialog for holding links separate from the group/tile layout — paste a URL (+ optional name), reorder by drag, remove, or promote one into an existing group as a real tile
- Scratchpad entries use the same icon fallback chain as tiles, and are saved in localStorage and included in JSON export/import (closes #4)

## 0.2.0 (2026-12-17)

- Tile icons: when no Icon is set, try a chain of common favicon paths (`favicon.ico`, `apple-touch-icon.png`, `apple-touch-icon-precomposed.png`, `favicon-32x32.png`, `favicon.svg`) before falling back to the initial-letter badge
- Tile editor: add a "Known app" picker with ~20 common self-hosted apps (Synology DSM, UniFi, Home Assistant, Pi-hole, Proxmox, Grafana, Nextcloud, Jellyfin, TrueNAS, etc.) that fills the Icon field with that vendor's own icon URL — useful for local admin consoles (e.g. Synology DSM, UniFi) whose favicon isn't discoverable at a standard path

## 0.1.1 (2026-12-17)

- Add a default favicon (🏠) for the page's own browser tab, via inline SVG data URI — no external file, no network call

## 0.1.0 (2026-12-17)

- Initial release: single-file startup page (`index.html`) with no server or dependencies
- Groups of tiles with emoji, image URL or favicon icons; edit mode to add, edit, delete and drag tiles between groups
- Groups shown in bordered boxes, freely movable (10px snap) and resizable in both directions, with Auto size and Reset layout
- Configurable icon size (default 20px)
- Clock, date and search bar with selectable search engine
- Themes: Dark, Light, Catppuccin Mocha
- Settings saved in localStorage; JSON export and import for portability
- 30 rolling automatic backups with a restore option, a configurable "backup due" reminder (default 7 days), and an optional autosave file in Chromium browsers
- `.gitignore` keeps personal config exports out of the repo
