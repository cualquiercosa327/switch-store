# ActionSTORE Switch v2.9.20

**Built from the 2.9.19 console reports — plus the ActionSTORE PS3 fixes and the
new name and icon.**

## Renamed: ActionSTORE Switch

- The storefront is now **ActionSTORE Switch** everywhere the app shows a name:
  the PS5 home-screen tile (`sce_sys/param.json` `titleName`), the native app
  top bar and window title, diagnostics, the web storefront, the launch script
  (`ActionStoreSwitch.bat`) and the docs.
- New app icon: the ActionSTORE Switch artwork replaces the old icon on the PS5
  tile (`sce_sys/icon0.png`), the top-bar brand mark, the web header/favicon
  and `docs/icon.png`.
- The release zip is now `ActionStoreSwitch-PPSA99422-vX.Y.Z.zip`. Existing
  installs still update in place — the updater accepts any release asset whose
  name contains `PPSA99422` — and the v2.9.20 release also carries the old
  `SwitchStore-PPSA99422-` name as a second asset so v2.9.19's fallback URL
  keeps working. Title id (`PPSA99422`), contentId, install paths and the
  `/data/switchstore` data folder are unchanged.

## Firmware 14.00–14.42 works (ActionSTORE PS3 fix)

- `switchd.elf`, `updater.elf` and the app itself are now built against the
  current PS5 payload SDK, whose runtime knows the kernel offsets for 14.00,
  14.10, 14.20, 14.22, 14.23, 14.40 and 14.42. The old build's
  `__kernel_init` stopped at 13.60 and returned before `main()` on 14.x — which
  is why the ELF loader accepted `switchd.elf` and the app sat in the
  "service started from /app0/switchd.elf" loop until the in-process fallback
  finally started (225 consoles in the v2.9.19 reports). Every firmware from
  13.60 down to 1.00 keeps working.
- Diagnostics now report the firmware: `switchd 2.9.20 starting (firmware 14.10,
  0x14100000)` in the log, a `firmware:` line in every report, `fw=14.10` in
  the upload message and `firmware` in `/api/status`.

## Fixed: the service-start loop (v2.9.19 reports)

- When the ELF loader accepts the payload but no service answers, the app now
  falls back to its in-process service **6 s after the first send** instead of
  waiting for the resend loop to fail (it never did while the payload was being
  re-sent every 6 s — consoles sat in the loop for up to 15 minutes).
- Payload resends back off (5 s, 8 s, then every 15 s) and only the first two
  sends are logged, instead of ~150 identical `service started from` lines.
- An old app instance left alive after a self-update no longer restarts a
  **newer** service (ActionSTORE PS3 v0.3.15 parity).

## Fixed: romslab detail hammering (v2.9.19 reports)

- The per-game detail failure cooldown evicted the wrong entry once its table
  was full: newly cooled games were dropped first, so the same few posts that
  answer romslab 502 were fetched again and again (post 100312 was fetched
  1,147 times in one day in the reports). The table now evicts only entries
  whose cooldown has expired, holds 2,048 entries, and an on-demand page open
  of a game that is already cooling can no longer escalate its cooldown from
  10 minutes to 6 hours on every tap.

## Clearer download and unpack errors

- A completed transfer whose HTTP status is not 200/206 (503, 500, 403…) is no
  longer reported as "download failed: No error (HTTP 503)": the store now
  says "the download server answered HTTP 503 instead of the file", "the
  download server refused the link (HTTP 403) — try again or pick another
  mirror", or "the download link is dead (HTTP 404) — try another mirror".
- FileKeeper 404/410 now reads "the FileKeeper link is dead (HTTP 404) — try
  another mirror" and the game is excluded like other dead links.
- Extracted game dumps (Switch 2 / emulator `romfs`/`exefs` archives that hold
  no installable `.nsp/.xci/.nsz/.nup`) now say "archive is a game dump
  (romfs/exefs files), not an installable .nsp/.xci/.nsz/.nup" — the old
  generic "did not contain" hid what the archive actually was. The dump
  detector also recognises `.nca`, `.nso`, `.npdm` and `/romfs` paths.
- Running out of space while unpacking now says "not enough free space on the
  console — unpack stopped" instead of `disk write failed (28)`.

## Self-update

- If the app is still alive 12 s after the updater payload was sent to the ELF
  loader, it is sent again (up to twice); after 30 s the overlay tells you to
  close and reopen the store (ActionSTORE PS3 v0.3.14 parity).
- `native/tools/deploy.ps1` deletes the remote file before uploading, so files
  left root-owned by the self-updater can be replaced over FTP (PS3 parity).

- Version 2.9.20 (`contentVersion` `02.009.020`).
