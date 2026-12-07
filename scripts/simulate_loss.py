import os
import sys


if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/simulate_loss.py ORIGINAL_KEY")

file_key = sys.argv[1]
bucket = os.environ["S3_BUCKET"]
run_id = os.environ["RUN_ID"]
allowed_prefix = f"originals/{run_id}/"
if not file_key.startswith(allowed_prefix) or file_key == allowed_prefix:
    raise SystemExit("Refusing deletion: key must belong to this RUN_ID's originals/ prefix")

import boto3

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("S3_ENDPOINT_URL") or "http://localhost:9000",
)
s3.delete_object(Bucket=bucket, Key=file_key)
print("Deleted original object for the recovery exercise.")
