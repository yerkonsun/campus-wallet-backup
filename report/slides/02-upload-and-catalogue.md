# 2 — Upload and catalogue

- FastAPI accepts an upload up to 5 MiB and rejects empty files.
- It computes SHA-256 and stores metadata: file ID, run ID, owner, original name, size, hash, and status.
- Original object key: `originals/{RUN_ID}/{FILE_ID}/{filename}`
- Recorded sample: `54fc5ddf-93ba-45d5-9792-0b1315724c8d` · 47 bytes · run `CWFB-YERKON-RUN01`

*Speaker cue: The sample hash is recorded in the evidence directory; no credentials are included.*
