# 4 — Loss simulation and restore

- The exercise removed only the original object under this run's `originals/` prefix.
- Restore required a `VERIFIED` backup and copied it to `restored/`.
- The API checked the restored SHA-256 against the catalogue before returning `RESTORED`.
- Original, backup, and restored files all matched: `e50528bf…cbbb2ea`.

**Integration test:** `1 passed, 2 warnings`.

*Speaker cue: The warnings were botocore deprecations, not test failures.*
