import os
from pyspark.sql import SparkSession, functions as F

BUCKET = os.environ["S3_BUCKET"]
spark = (SparkSession.builder.appName("check-silver")
    .config("spark.hadoop.fs.s3a.endpoint", "https://" + os.environ["AWS_S3_ENDPOINT"])
    .config("spark.hadoop.fs.s3a.access.key", os.environ["AWS_ACCESS_KEY_ID"])
    .config("spark.hadoop.fs.s3a.secret.key", os.environ["AWS_SECRET_ACCESS_KEY"])
    .config("spark.hadoop.fs.s3a.session.token", os.environ["AWS_SESSION_TOKEN"])
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .getOrCreate())

s = spark.read.parquet(f"s3a://{BUCKET}/silver/caract/")
print("silver rows:", s.count())
s.show(5, truncate=False)
print("accidents by hour:")
s.groupBy("hour").count().orderBy("hour").show(24)