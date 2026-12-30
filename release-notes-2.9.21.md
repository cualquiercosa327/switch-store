# ActionSTORE Switch v2.9.21

**Built from the v2.9.20 reports: romslab 403 fixes + the download folder can be
changed (and follows EglantinePS5's own Game files setting).**

## Downloads follow EglantinePS5's game files folder

- EglantinePS5 lets you choose the **Game files folder** in Settings > Game
  files; it stores that choice in `/data/eglantineps5/config/eglantineps5.json`
  (`"game_files"`), and older alphas kept it in `assets-dir.txt`. The store now
  reads that setting and downloads into `<folder>/roms` (games) and
  `<folder>/updates` (updates & DLC) instead of always writing to the two fixed
  `/data/eglantineps5/...` folders. The default stays `/data/eglantineps5`.
- State badges, the Library tab, delete, the library-file map and the
  "In Eglantine" messages all use the active folder.

## Change the download folder in the store

- **Library tab > Triangle** opens a folder editor (on-screen keyboard,
  lowercase + `/`). Type the game files folder you chose in EglantinePS5 (e.g.
  `/mnt/ext1/eden` or `/mnt/usb0/eden`); typing its `roms` or `updates`
  subfolder is accepted too and folded back to the parent folder. Leave it
  empty and save to go back to following EglantinePS5's own setting.
- The override is stored in `/data/switchstore/eglantine-root.txt` and the
  Library subtitle shows the active Games / Updates folders (amber when the
  folder is not reachable).
- If the chosen folder's drive is not mounted, a download is refused with
  "Eglantine folder not reachable" instead of creating folders on the root
  filesystem. A folder change is refused while a download is running.
- New status fields: `eglRoot`, `eglRoms`, `eglUpdates`, `eglSource`,
  `eglUsable`; new endpoint `POST /api/eglantine-root {path}`.

## Fixed: romslab answered 403 to catalogue and detail fetches

- On 30 December 2026 romslab's Cloudflare rule started answering **403
  Forbidden** to requests without a `Referer` header. In the v2.9.20 reports
  that was 12,357 detail fetch 403s (1,303 posts) and 580 crawl pages, and
  romslab source probes also failed ("crawl: 1 source probe(s) failed").
- `switchd` now sends `Referer: https://romslab.com/` on romslab requests
  (crawl API, WP media, post pages / detail fetch and the source probes).
  Host test: catalogue crawl of romslab pages 1-24+ with zero 403s and detail
  responses with their download options again.

## Fixed: folder editor / diagnostics

- Diagnostics now include `eglantine: root=... roms=... updates=... source=...`
  and read the app log from the active Eglantine folder.

- Version 2.9.21 (`contentVersion` `02.009.021`).
