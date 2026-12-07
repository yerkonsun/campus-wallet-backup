# Campus Wallet recovery run

- Run ID: `CWFB-YERKON-RUN01`
- Git revision used for the recorded run: `6cc04dcf44a5adc26d1e22b6dc01796947e641b9`
- Branch: `main`
- Docker Compose: `v5.7.1`
- Recorded services: API healthy on `127.0.0.1:8003`; `backup-worker-1`, MinIO, and YugabyteDB `yb1` running.
- Recovery integration test: `1 passed, 2 warnings` in 2.55 s. Both warnings are botocore deprecations for `datetime.utcnow()`.
- Recovery result: backup job `VERIFIED`; original object removed; restore returned `RESTORED`.
- SHA-256: original, downloaded backup, and restored file all matched `e50528bf14783c360875874a1e444f043c233fd24d04ecf03de47a429cbbb2ea`.

## Provenance and limits

This manifest records the actual terminal output supplied in the “Backup Recovery Assignment” chat on 2026-12-07. It is not a fresh deployment capture from the current audit environment. The current environment cannot connect to the Docker daemon, so service state and the recovery test could not be independently rerun here. The recorded test output is preserved in `integration-test.txt`.

This run uses one YugabyteDB node and one backup worker. It demonstrates file-level backup and restore, not host-level high availability, cluster quorum behavior, or performance under load. No raw S3 inventory output or screenshot was supplied, so none is claimed here.
