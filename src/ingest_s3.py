import os
import boto3

BUCKET = os.environ.get("S3_BUCKET", "S3_BUCKET=nom python src/ingest_s3.py")

s3 = boto3.client("s3", endpoint_url="https://" + os.environ["AWS_S3_ENDPOINT"])
s3.upload_file("caract-2025-reduced.csv", BUCKET, "raw/caract-2025-reduced.csv")
print("uploaded to s3://" + BUCKET + "/raw/caract-2025-reduced.csv")
