# 1 — Problem and architecture

**Goal:** recover a file after its original object is lost.

`Client → FastAPI → YugabyteDB catalogue`

`                 ↘ MinIO originals/ → backup worker → backups/`

`                                                   ↓ SHA-256 verified`

**Scope:** one database node, one worker, local MinIO. The wallet cluster and failure experiments belong to the later final-project scope.

*Speaker cue: The catalogue stores identity and status; MinIO stores file bytes.*
