# Dead-end audit: hand-off (started 2026-11-05)

Read this first if the session restarts. User asked: audit every setup field in every module, find where it should appear, list all dead ends, then fix them, recheck, mark done. Order: RSS+RS, FDS+FD, HKS+HK, then the rest. The UI will be frozen and shown to a client; JavaScript comes later. Pages are hand-edited HTML + CSS.

Backup before any fix: `../live screens_ARCHIVE/before-flow-audit-2026-11-05.tar.gz`.

## Tools (all re-runnable)
- `python tools/flow-extract.py` rebuilds `docs/flow-audit/pages.json` (run after fixes, 90 s).
- `python tools/flow-verify.py rss ops deep --fails` setup field → screen checks. Rules in `docs/flow-audit/rules-rss.txt`, `rules-ops.txt`.
- `python tools/flow-masters.py` setup master lists against every dropdown (`masters.json`, output `masters.md`).
- `python tools/flow-deadends.py` dead buttons, placeholders, unreachable pop-ups, orphans.
- `python tools/flow-setup-fields.py <module>` how far each label travels.

## Status
See `docs/flow-audit/DEAD_ENDS.md` (register + fix status).
All fix rounds have been applied (2026-11-05); the hotel's real demo values in DEAD_ENDS.md section 6 are the only input awaited. Seasons follow RSS-09, rates follow RSS-08.
Fix scripts: `docs/flow-audit/scripts/` (idempotent; each marks what it added with `data-flow="…"`).
