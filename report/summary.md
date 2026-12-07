# Campus Wallet Backup & Recovery — Endterm Pre-defense

**Run:** `CWFB-YERKON-RUN01` · **Recorded revision:** `6cc04dcf44a5adc26d1e22b6dc01796947e641b9` · **Scope:** Part A, A1–A5

## 1. Goal and implementation

The pre-defense scope is a file upload and recovery workflow. FastAPI accepts a file, stores it in MinIO under an `originals/` key, and records its ID, owner, filename, size, run ID, and SHA-256 in YugabyteDB. A backup worker copies the object to `backups/`, reads the copy back, and compares its SHA-256 with the catalogue value. The worker marks the job `VERIFIED` and file `BACKED_UP` only after the comparison succeeds. The restore endpoint requires a verified backup, copies it to `restored/`, checks the restored bytes against the catalogue hash, and records `RESTORED`.

The upload endpoint rejects empty files and files larger than 5 MiB. Mutating API routes require the admin token. Compose binds API, database, and MinIO ports to loopback. `.env` is ignored and is not tracked; `.env.example` is the only tracked environment file. The application, worker, schema, loss simulator, and integration test are present in the repository.

## 2. Recorded result

The recorded deployment used one YugabyteDB node, one API, one backup worker, and local MinIO. The user-provided terminal output reports the API healthy, the other three services running, and Docker Compose v5.7.1. The run ID was `CWFB-YERKON-RUN01`.

For file `54fc5ddf-93ba-45d5-9792-0b1315724c8d`, the catalogue reported backup job `VERIFIED`. The exercise deleted the original object, restored it from the verified backup, and returned status `RESTORED`. SHA-256 for the original, downloaded backup, and restored file matched: `e50528bf14783c360875874a1e444f043c233fd24d04ecf03de47a429cbbb2ea`. The specified integration test reported `1 passed, 2 warnings in 2.55s`. The warnings are botocore deprecations concerning `datetime.utcnow()`; they did not fail the test.

The evidence files under `evidence/` preserve the supplied result and label it as a transcription. The current audit environment cannot access the Docker daemon, so it was not possible to repeat the deployment or integration test during this audit.

## 3. Requirement review and remaining work

| Requirement | Finding |
|---|---|
| A1 — local MinIO/configuration and protected credentials | Compose and `.env.example` are present. `.env` is ignored and untracked. The earlier run shows MinIO running; bucket versioning was not evidenced. |
| A2 — database, API, worker | Earlier service output shows the four expected services running and the API healthy. |
| A3 — upload, catalogue, verified backup | Earlier API output shows the file metadata and `VERIFIED`; the original and backup hashes matched. Raw object listings were not saved. |
| A4 — simulate loss and restore | Earlier output shows deletion, `RESTORED`, and matching original/backup/restored hashes. |
| A5 — integration test and submission materials | The required test passed in the recorded run. Report, evidence, and five slide files are now prepared; Git tags are still absent. |

This pre-defense run does not satisfy the separate final-project scope: it does not demonstrate the three-node cluster, two workers, quorum or Raft failure experiments, or load-test results. Do not present those as completed. The recorded report is tied to the run's source revision; after this package is committed, the final repository revision will differ, so recapture a run against the final tag if the instructor requires every report and screenshot to match the tagged commit exactly. Add raw S3 listings and bucket-versioning output if they are required for grading. The two deprecation warnings can be removed by updating the affected dependency when convenient.

## 4. Git and security state

At audit start, `main` and its local `origin/main` tracking ref both pointed to `6cc04dc`; the worktree had no tracked changes. The history contains four commits. There were no tags. `.env` was excluded by `.gitignore` and did not appear in tracked files. The new deliverables are not committed yet. Before committing, review the staged file list and confirm `.env` is absent; push and tag creation remain pending.

### Evidence basis

Runtime, hash, restore, and integration values above come from terminal output provided in the referenced chat on 2026-12-07. Source and Git configuration findings come from the repository audit. Docker-backed checks could not be repeated because the current environment received a permission error connecting to the Docker socket.
