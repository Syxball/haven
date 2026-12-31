## 1.5.1 (2026-12-31)

- Known-app icon picker: new "AI" group with 16 AI companies/tools (Anthropic/Claude, OpenAI/ChatGPT, Gemini, Mistral AI, Meta AI, Microsoft Copilot, Perplexity, DeepSeek, xAI/Grok, Stability AI, Midjourney, Runway, ElevenLabs, Hugging Face, Cohere, Character.AI). Moved Gemini out of "Companies & brands" into the new group to avoid a duplicate entry

## 1.5.0 (2026-12-30)

- Snippets and copy tiles support `{{name}}` variables (issue #42). Clicking one prompts for each placeholder's value with a live preview of the resolved text before copying; the same name used twice (case-insensitive) fills from one input. `{{date}}`, `{{today}}`, `{{time}}` and `{{now}}` fill in from the clock automatically instead, with no prompt. Text with no placeholders — the vast majority of existing snippets — still copies straight to the clipboard, unchanged. Applies everywhere copy-text is copied: the Snippets shelf, a pinned snippet tile, and a plain copy tile alike

## 1.4.0 (2026-12-28)

- Import JSON and Restore backup now show a "Review changes" dialog before committing (issue #19) — a summary of tabs/groups/tiles added, removed, changed or moved versus the current setup, with Cancel vs. Proceed, so an accidental wrong-file import or restore-to-the-wrong-backup can be caught before it lands
- Tiles get an optional Notes field (issue #20), shown as a hover tooltip, for reference text like a device model or admin login hint that isn't an action to perform. Carried through JSON export/import and counted in the new diff summary above
- Sync: if this page is open in more than one tab/window, saving in one now live-refreshes the others with a toast ("Updated in another tab") instead of silently setting up a later overwrite (issue #35). Listens for the `storage` event, which only fires in *other* tabs; doesn't force-close any dialog another tab has open

## 1.3.0 (2026-12-27)

- Search bar: keyword-triggered search shortcuts (issue #21). Type a shortcut's keyword as the first word (e.g. "imdb inception") to jump straight to that site instead of the default search engine; a "Going to <keyword>" hint appears under the search box as soon as the keyword matches, and disappears otherwise. Typing the keyword alone (no query after it) goes to that site's base search page. Shortcuts are editable from Settings — add/edit/delete a keyword + URL prefix pair; seeded with `imdb` and `wiki` as examples. Scoped down from the issue's original ticket-ID-regex design to simple first-word keyword matching, per what was actually asked for
- Settings: search shortcuts are now managed through a picker dropdown (pick a keyword, then Edit/Delete just that one) instead of an always-expanded list of rows, to keep the Settings dialog tidier as more shortcuts are added

## 1.2.1 (2026-12-26)

- Settings now shows the project name and current version ("haven v1.2.1") at the bottom, above the Done button

## 1.2.0 (2026-12-26)

- Remove "Reset layout" entirely (issue #41) — it was the last button left in the old bottom-of-board bar, with no replacement elsewhere; the board's free-layout positions can still be moved by hand while unlocked
- "Move to…" on a tile's right-click menu moves it to a chosen tab and, within it, a group or standalone — works across tabs, not just within the current one (issue #28). "Move to tab…" on a group's menu moves the whole group, with its tiles, to another tab (shown only when there's more than one tab). This closes out issue #28 — right-click coverage for groups, tabs and the empty board had already shipped earlier; this was the one remaining piece
- Scratchpad: each row now has an "Edit" button to change its name/URL in place (issue #33)
- Scratchpad: Ctrl/Cmd+V anywhere on the board (not while a text field or dialog has focus) bulk-adds every pasted line as a scratchpad entry; invalid (non-http/https) lines are skipped and the rest are still added (issue #32)
- Known-app icon picker: optgroups (Companies & brands, Languages, Self-hosted apps, Technology) and the apps within each now list alphabetically, case-insensitive (issue #25)
- Fix: importing a single exported tab (the "exportType: tab" JSON) was silently dropping its to-do cards — they're now carried over like tiles and groups are
- Snippets button now has a count badge, matching Scratchpad's
- Settings: two new checkboxes to show/hide the Scratchpad and Snippets header count badges independently, both on by default (issue #40)
- Fix: tiles in a group could end up visibly different shapes after resizing — a tile's own name wrapping to 2 lines made it taller than shorter-named neighbors, and CSS Grid's default row-stretch then puffed the shorter ones out further to match. Names now clamp to a fixed 2-line height (ellipsis if longer) and the grid no longer stretches tiles to their row's tallest neighbor, so every tile is the same size regardless of name length or what else is in its row
- Press "/" from anywhere on the board to jump focus to the search bar (issue #11, partial — just the search shortcut for now). A small "/" hint shows on the right of the search box when it's empty and unfocused, and disappears once you click in or type

## 1.1.0 (2026-12-25)

- Security/privacy: automatic favicon lookup for tiles without an icon is now off by default, behind a new Settings toggle ("Automatically look up icons for tiles without one set"). Previously every tile without a manually-set icon silently probed its origin's `favicon.ico`/`apple-touch-icon.png`/etc. on every render, revealing visits to those sites just by opening this page — closes #7
- Import sanitizes the new `autoFavicon` setting to a boolean
- Default sample "GitHub" tile now ships with an explicit icon URL instead of relying on the (now off) favicon lookup
- Add 15 more icons to the "Known app" picker's Companies & brands group: Audible, Epic Games Store, GOG, Goodreads, HP, Humble Bundle, itch.io, Libby, Lutris, Steam, Twitch, Wikipedia, WineHQ, Xbox, YNAB. Every entry's icon URL was curl-verified (200) against its vendor's own site; Battle.net and PlayStation were looked at but skipped (no working vendor-hosted favicon)
- Security: `safeUrl` now strips any `user:pass@` userinfo from a URL before it's saved, so a credential typed or pasted into a tile, scratchpad entry, or custom search engine never ends up stored in localStorage, a backup, or an exported JSON file — applied at tile-dialog save, scratchpad add, and all JSON import paths (full config, single tab, single group) — closes #37. URLs without credentials are returned completely unchanged
- Security: JSON import now rejects a file over 5 MB before parsing it, with a clear message, instead of failing later (or silently) once it's too big to fit in localStorage
- Security: if an imported config/tab/group contains tile or scratchpad icons hosted on an external site (not emoji, a data URI, or blank), importing now asks for confirmation first, since loading them will make a request to those sites every time this page opens — closes #38
- Security: add a Content-Security-Policy meta tag hardening against unexpected code execution (`script-src`/`object-src`/`base-uri`/`form-action`/`frame-src`/`worker-src`/`manifest-src` locked down, no `'unsafe-eval'`) while explicitly keeping `img-src` open to `http:`/`https:`/`data:` so the favicon fallback chain, image-URL icons and Known-app vendor icons keep working. `script-src`/`style-src` still need `'unsafe-inline'` since the whole app is one inline file with no build step — see issue #36. Not a "no network calls" policy (the app intentionally makes some for icons); narrower than originally filed
- Replace the "Edit"/"Done" text button with a lock icon (🔒/🔓) next to Settings, and split what it gates: **locked** (default) now leaves every content action available — add/edit/delete/clone a tile, rename/clone/export/delete a group, rename/clone/export/delete a tab, and the right-click menu's Edit/Delete items (previously edit-mode-only). **Unlocked** is reserved for structural changes only: dragging tiles/groups to move them, resizing a group, dragging tiles between groups, tab drag-reorder, standalone-tile arrow-key nudging, and Auto size / Reset layout — closes #27
- Group and tab tool buttons (Rename, Clone, Export, Delete, etc.) are no longer shown only in edit mode — they're revealed by hovering (or keyboard-focusing) a group's heading or a tab button, locked or not. "+ Add tile" (per group), "+ Add category" and "+ Add standalone tile" are now always visible, matching "+ Add link"'s existing always-on behavior from v0.6.0
- Remove the inline Clone/Delete overlay buttons that used to sit on a tile's corners while unlocked — redundant now that the right-click menu's Edit/Delete/Duplicate work regardless of lock state
- Remove each group's "+ Add tile" button; right-click anywhere in a group (its heading or its empty space) instead, for a new menu with Add tile, Rename, Clone, Export, Delete (always), plus Move up/down and Auto size (while unlocked). Group tools no longer appear as a hover-revealed button row, and right-clicking a tile no longer also opens the group's menu underneath it
- Right-click the empty board space outside any group for Add tile / Add group, alongside the existing bottom-of-board buttons
- Tabs: replace the hover-revealed tool row (Rename ✎, Clone tab ⧉, Export ⬇, Delete ×) with a right-click menu, matching tiles/groups/canvas — left-click still just switches tabs
- New board item: to-do cards (issue #29). A resizable/draggable card (like a group) holding a checklist. Right-click it for Add item, Clear done, Rename, Clone, Export, Delete, plus Move up/down and Auto size while unlocked; right-click an item for Edit/Delete. Add one via "+ Add to-do card" or right-clicking the empty board. Done items hide after a configurable number of minutes and are deleted for good after a configurable number of days (both in Settings, default 10 min / 30 days, 0 = never)
- New global feature: Snippets shelf (issue #30), opened from a header button. A list of saved copy-text snippets, independent of any tab, with click-to-copy and "Pin to board" to drop a one-click copy tile for one onto the current board. A pinned tile stays linked to its shelf entry — editing the text from either place updates both. Right-click the empty canvas or inside a group for "Add snippet" to create one and pin it in one step. Deleting a shelf entry that's pinned somewhere converts those tiles into independent, no-longer-synced copy tiles rather than breaking them. A single tab/group export no longer travels with a dangling snippet link — a linked tile is turned into an independent snapshot of its current text first
- Refactored the right-click menus (tile, group, tab, canvas, to-do card/item) onto two small shared helpers instead of near-duplicated positioning/dismissal code in each
- Remove the header's "+ Add link" button (issue #39) — deprecated now that right-clicking the empty board or a group's inside for "Add tile" does the same thing
- Remove the bottom-of-board "+ Add category", "+ Add standalone tile" and "+ Add to-do card" buttons — all three are now redundant with the canvas right-click menu's Add group / Add tile / Add to-do card items. "Reset layout" is the only button left in that bottom bar

## 1.0.1 (2026-12-21)

- Branding: browser tab title changed from "Start" to "Haven"; favicon changed from 🏠 to 🏮 (lantern)
- Renamed `index.html` to `haven.html`, matching the project's new name

## 1.0.0 (2026-12-21)

- Version bumped to 1.0.0 as part of renaming the project (and its GitHub repo) from `html-startup-page` to **haven**; no functional changes

## 0.10.0 (2026-12-20)

- New tile type: "Copy text" (`type: 'copy'`), alongside the existing "Link" type, selectable in the tile dialog. A copy tile stores `text` instead of `url` and renders as a `<button>` (not an `<a>`), so clicking it copies the stored text to the clipboard rather than navigating — useful for IPs, SSH commands, canned responses
- Copy uses the Clipboard API with the same `execCommand` fallback as the tile context menu's "Copy link"; defaults to a 📋 icon when none is set
- The right-click menu adapts per tile type: copy tiles show Copy/Duplicate (+Edit/Delete in edit mode) instead of Open in new tab/Copy link
- Clone, drag-reorder, group/tab export-import, and JSON import/export all carry `type`/`text` through unchanged — closes #17

## 0.9.0 (2026-12-20)

- Right-click (or long-press-equivalent) a tile for a small floating menu, dismissed on outside click, Escape, or another right-click: Open in new tab, Copy link (Clipboard API with an `execCommand('copy')` fallback for `file://` pages), and Duplicate are always available; Edit and Delete are added only while in edit mode, matching how those two already behave everywhere else
- Extracted `cloneTileInPlace`/`deleteTile` out of the tile's own Clone/Delete buttons so the context menu and the buttons share one code path — closes #16

## 0.8.0 (2026-12-20)

- Tile tools gain a Clone (⧉) button next to Delete, inserting a copy right after the original (fresh ID; standalone tiles get a new collision-free spot) — closes #14
- Group tools gain Clone and Export buttons: Clone deep-copies the group and its tiles with fresh IDs (offset position if the tab uses free layout); Export downloads the group as its own `startpage-group-*.json` file
- Tab tools gain an Export (⬇) button that downloads the tab (its groups, standalone tiles and layout) as its own `startpage-tab-*.json` file — closes #15
- JSON import now auto-detects a single-tab or single-group export (`exportType: "tab"`/`"category"`) alongside the existing full-config shape: a tab import is appended as a new tab and made active; a group import is appended to the current tab's groups, all with fresh IDs so it can't collide with existing data

## 0.7.0 (2026-12-20)

- Expand the tile editor's "Known app" icon picker beyond self-hosted admin consoles: `KNOWN_APPS` is now grouped into four optgroups — Self-hosted apps (plus Fing and TP-Link), Companies & brands (Amazon, Amazon Luna, AWS, Apple, Atlassian/Jira, Cloudflare, Discord, Dropbox, Figma, Gemini, GitHub, GitLab, Google, Jefferies, LinkedIn, Microsoft, Netflix, Notion, Reddit, Slack, Spotify, Trello, X, YouTube), Technology (Docker, Kubernetes, Git, Nginx, Linux, PostgreSQL, MySQL, MongoDB, Redis, Node.js), and Languages (Python, Go, Rust, Java, TypeScript, JavaScript, PHP, Ruby, Swift, Kotlin, C++)
- Every new entry's icon URL was curl-verified (200) against its vendor's own site before being added, matching the existing list's bar — closes #9

## 0.6.2 (2026-12-20)

- Security: add a `safeJSONParse` helper that strips `__proto__`/`constructor`/`prototype` keys via a `JSON.parse` reviver; applied to loading config from `localStorage`, the backups list, `getBackups()` (and so the restore flow), and the JSON import file — closes #6

## 0.6.1 (2026-12-20)

- Security: add a `safeUrl`/`isHttpUrl` helper restricting navigation to `http:`/`https:` schemes only; applied to tile `href` rendering, scratchpad row clicks, and the search bar's final URL (also guards against a malicious `cfg.engine`)
- The tile dialog and scratchpad "add" form now reject a non-http(s) URL outright instead of saving it
- JSON import sanitizes every tile/scratchpad `url` and falls back `cfg.engine` to the default if either isn't a valid http(s) URL (closes #5)
- Settings: move the "Reset" button out of the Export/Import row into its own clearly labeled "Reset to defaults" section at the bottom of the dialog

## 0.6.0 (2026-12-19)

- Remove the clock/date display and the 12/24-hour setting; tighten header spacing so content sits higher
- Rework the header into a 3-column layout: tabs on the left, search bar truly centered, action buttons on the right; a subtle divider line separates the header from the page, and another separates each group's title from its tiles
- Tab bar: the "+" add-tab button is now always visible (not edit-mode only); tabs shrink and truncate instead of overlapping the search bar when there are too many; tab tools trimmed to Rename (✎) and Delete (×) in edit mode, with drag-and-drop reordering replacing the old move-left/right buttons; add a Clone tab (⧉) button that duplicates a tab's groups and tiles with fresh IDs
- Add a "+ Add link" header button (between Scratchpad and Edit) that opens the tile dialog to add a link without entering edit mode
- Scratchpad: replace the "→ Tile" action with "Add to Board" (adds the link as a standalone tile on the current tab); add a "Keep links in scratchpad after adding to board" setting (default off, matching the old auto-remove behavior); add a count badge on the Scratchpad button showing how many links are saved (closes #8)
- Tile dialog: add a "Group" dropdown to choose which group a tile belongs to (or "No group" for standalone on the board), usable when adding or editing any tile
- Deleting a group that still has tiles now asks whether to cancel, keep the links (moved to standalone tiles on the board), or delete the links too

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
