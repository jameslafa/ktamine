# Changelog

## 0.2.1 — 2026-12-08

- Fixed sessions ending early when "Allow display to sleep" and "End session when
  the screen locks" were both on: the automatic screen lock ended the session.
  The lock option is now ignored and greyed out while the display can sleep

## 0.2.0 — 2026-11-22

- New "While uploading" session: stays awake while the computer sends at least
  500 kB/s over the network, whatever program does it (rsync, scp, cloud sync…).
  Ends after 2 minutes without such an upload, so short pauses are tolerated.
  The tray shows the current rate

## 0.1.2 — 2026-11-22

- "While downloading" now shows what it is tracking in the tray tooltip and menu
  status: the name of the file being written (plus how many others), or
  "waiting for a download to start" when nothing is growing yet

## 0.1.1 — 2026-10-17

- "While downloading" now sees downloads in nested folders (up to six levels
  deep), e.g. Free Download Manager's `Downloads/<name>/<host>/`; before, the
  session could end while a download was still running
- "While an app is running…" now lists apps started by a login autostart entry,
  such as Free Download Manager
- The menu item shows the watched folder: "While downloading in ~/Downloads"
- The end notification says "No download activity", since pausing a download
  also ends the session

## 0.1.0 — 2026-10-17

First release.

- Tray icon: left-click to keep the computer awake, click again to let it sleep
- Keep awake indefinitely, for 15 minutes to 8 hours, a custom number of minutes,
  or until a clock time
- Keep awake while an app is running, or while files are downloading into a
  chosen folder
- Default duration for left-click, the shortcut and `--on`
- Reminder notification before a timer ends, with +15 min … +2 hours buttons
- "Allow display to sleep" to keep the computer awake with the screen off
- Optionally end the session when you suspend the computer or lock the screen
- Global shortcut (Meta+Shift+K by default), changeable from the menu
- `--toggle`, `--on` and `--off` command-line options
- Start at login
