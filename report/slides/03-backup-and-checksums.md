# 3 — Both hashes must match before verification

1. Worker claims a pending job with a lease.
2. It reads the original and checks it against the catalogue SHA-256.
3. It copies the bytes to `backups/{RUN_ID}/{FILE_ID}/{filename}` and reads them back.
4. Matching hash → job `VERIFIED`, file `BACKED_UP`.

**Recorded result:** original and backup SHA-256 both `e50528bf…cbbb2ea`.

*Speaker cue: A successful copy alone is not enough; the worker verifies the copied bytes before marking the job complete.*
