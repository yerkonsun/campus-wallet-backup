# Campus Wallet Backup & Recovery — Endterm Pre-Defense

**Run:** `CWFB-YERKON-RUN01` · **Recorded revision:** `6cc04dcf44a5adc26d1e22b6dc01796947e641b9` · **Scope:** Part A, A1–A5

## 1. Goal and implementation

The pre-defense scope is a file upload and recovery workflow. FastAPI accepts a file, stores it in MinIO under an `originals/` key, and records its ID, owner, filename, size, run ID, and SHA-256 checksum in YugabyteDB.

A backup worker copies the object to `backups/`, reads the copy back, and compares its SHA-256 checksum with the catalogue value. The worker marks the backup job `VERIFIED` and the file `BACKED_UP` only after the integrity check succeeds.

The restore endpoint requires a verified backup, copies it to `restored/`, checks the restored bytes against the catalogue checksum, and records the `RESTORED` status.

The upload endpoint rejects empty files and files larger than 5 MiB. Mutating API routes require the admin token. Compose binds the API, database, and MinIO ports to loopback. The `.env` file is ignored by Git and must not be committed; `.env.example` is the tracked example configuration.

The repository contains the application, worker, database schema, loss simulator, and integration test required for the pre-defense workflow.

## 2. Recorded result

The recorded deployment used one YugabyteDB node, one API, one backup worker, and local MinIO. The previously recorded terminal output showed the API as healthy and the other three services running. The reported Docker Compose version was `v5.7.1`.

The test file had ID `f1a1f3fe-df52-4ad0-a650-0c7e3cb4914d`. The catalogue reported the backup job as `VERIFIED`. The original object was deleted to simulate data loss, after which the restore endpoint returned status `RESTORED`.

The SHA-256 checksum of the original file, downloaded backup, and restored file matched:

`e50528bf14783c360875874a1e444f043c233fd24d04ecf03de47a429cbbb2ea`

The recorded integration test, `test_upload_backup_loss_and_restore`, reported **1 passed, 2 warnings**. The warnings concerned the deprecated `datetime.datetime.utcnow()` usage in botocore; they did not cause the test to fail.

The evidence files in `evidence/` preserve the recorded results. The run manifest records the run ID, test file ID, checksum, and test outcome. These results describe the recorded test run and should not be presented as a fresh test execution.

## 3. Requirement review and remaining work

| Requirement | Finding |
|---|---|
| A1 — Local MinIO/configuration and protected credentials | Compose and `.env.example` are present. `.env` is ignored and was not tracked in the previously checked Git state. MinIO was reported running. Bucket versioning should be supported by saved command output if required for grading. |
| A2 — Database, API, and worker | Earlier terminal output showed the API healthy and the database, MinIO, and backup worker running. |
| A3 — Upload, catalogue, and verified backup | The recorded API result showed the file metadata and `VERIFIED` backup status. The original and backup SHA-256 checksums matched. Raw object listings were not included in the recorded evidence described here. |
| A4 — Simulated loss and restore | The recorded exercise showed deletion of the original, a successful restore, and matching checksums for the original, backup, and restored file. |
| A5 — Integration test and submission materials | The recorded integration test passed. Evidence and the run manifest are present. Confirm that the final report and all five required slides are saved in their intended locations. |

This pre-defense run does not demonstrate the separate Final Project requirements. It does not establish successful operation of a three-node YugabyteDB cluster, two backup workers, quorum or Raft failure experiments, or load-test results. These must not be presented as completed unless supported by additional evidence.

The recorded test was associated with revision `6cc04dcf44a5adc26d1e22b6dc01796947e641b9`. Later documentation commits do not change which revision was used for that recorded run. If the instructor requires evidence from the exact final tagged revision, rerun the required checks on that revision and update the evidence accordingly.

If required by the grading rubric, add saved output for bucket versioning and raw S3 object listings. The two deprecation warnings can be addressed separately by updating the affected dependency when appropriate.

## 4. Git and security state

The recorded test revision is `6cc04dcf44a5adc26d1e22b6dc01796947e641b9`. The repository has subsequently received documentation commits for the pre-defense evidence and run manifest.

The latest previously reported local Git state was:

- Current branch: `main`
- Local `HEAD`: `45acdad` — `docs: record endterm recovery evidence`
- Previous evidence commit: `dddd149` — `docs: record passing integration test`
- `origin/main`: `c30cfb0` — `docs: add endterm recovery evidence and slides`
- Local `main` was two commits ahead of `origin/main`.
- Tags `endterm` and `endterm-pre-defense` pointed to `c30cfb0`, not to the latest local commit.
- Temporary test files `sample.txt`, `backup-copy.txt`, and `restored-copy.txt` were untracked and retained for demonstration.

The earlier checks showed that `.env` was ignored and not tracked. Before submission, verify the current state again, ensure `.env` is absent from the staged files, and decide whether the latest documentation commits should be pushed. Do not move the existing tags until the final report, slides, and evidence have been reviewed.

## 5. Evidence basis and limitations

The runtime, checksum, restore, and integration-test results in this report come from terminal output recorded on 7 December 2026. The Git details reflect the latest state reported in the project conversation and must be reconfirmed before submission.

A fresh Docker-backed audit was not completed as part of this report update. Therefore, the recorded results should not be described as having been independently reproduced during the audit.

## 6. Conclusion

The recorded pre-defense run demonstrated the core file backup and recovery workflow: file upload, catalogue metadata, backup verification, simulated loss of the original, and restoration from a verified backup. The SHA-256 checksums matched across the original, backup, and restored copies, and the recorded integration test passed.

The submission should retain the evidence and manifest, include the required slides, and clearly distinguish the completed pre-defense workflow from the additional requirements of the Final Project.

**RUN_ID:** `CWFB-YERKON-RUN01`

**File ID:** `f1a1f3fe-df52-4ad0-a650-0c7e3cb4914d`

**Recorded test revision:** `6cc04dcf44a5adc26d1e22b6dc01796947e641b9`
