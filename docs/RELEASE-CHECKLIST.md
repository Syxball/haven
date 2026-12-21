# Release Checklist - 0.1.0 (MINOR)

## 1. New this release

- [ ] Single-file page opens from disk with no errors - manual: open `haven.html` in Firefox and check the browser console is clean
- [ ] Tiles: add, edit, delete, and drag between groups; icons from emoji, URL and favicon - manual
- [ ] Groups in bordered boxes; move by heading drag, resize via corner handle, Auto size, Reset layout - manual: confirm positions and sizes survive a reload
- [ ] Configurable icon size (default 20px) - manual: slider updates live and persists
- [ ] Clock, date, search bar and search engine choice - manual
- [ ] Themes: Dark, Light, Catppuccin Mocha - manual: switch each and check Settings dialog is readable
- [ ] JSON export and import round-trip, including positions and sizes - manual
- [ ] 30 rolling backups and Restore - manual
- [ ] Backup reminder (set to 1 day or test by adjusting the stored date) - manual
- [ ] Autosave file link (Chrome/Edge/Arc) - manual; confirm Firefox shows the "not supported" note instead
- [ ] Personal config exports are ignored by git (`git status` after saving an export in the repo folder) - manual

## 2. Manual regression tests

- [ ] Page loads with default sample tiles on a fresh browser profile
- [ ] Adding, renaming and deleting a group works in both automatic and free layout
- [ ] Edit mode off hides all edit controls and resize handles
- [ ] Import of an older export still loads

## 3. Automated test suite

- [ ] N/A - single HTML file with no automated tests (all testing is manual, see above)
