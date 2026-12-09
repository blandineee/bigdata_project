import os
from pyspark.sql import SparkSession, functions as F

BUCKET = os.environ["S3_BUCKET"]
spark = (SparkSession.builder.appName("clean-caract")
    .config("spark.hadoop.fs.s3a.endpoint", "https://" + os.environ["AWS_S3_ENDPOINT"])
    .config("spark.hadoop.fs.s3a.access.key", os.environ["AWS_ACCESS_KEY_ID"])
    .config("spark.hadoop.fs.s3a.secret.key", os.environ["AWS_SECRET_ACCESS_KEY"])
    .config("spark.hadoop.fs.s3a.session.token", os.environ["AWS_SESSION_TOKEN"])
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .getOrCreate())

df = spark.read.csv(f"s3a://{BUCKET}/raw/caract-2025-reduced.csv",
                    header=True, sep=";", inferSchema=True)
n_in = df.count()

clean = (df
    .withColumn("hour", F.hour("hrmn"))
    .withColumn("minute", F.minute("hrmn"))
    .withColumn("time_hhmm", F.date_format("hrmn", "HH:mm"))
    .withColumn("lat", F.regexp_replace(F.trim("lat"), ",", ".").cast("double"))
    .withColumn("long", F.regexp_replace(F.trim("long"), ",", ".").cast("double"))
    .withColumn("is_overseas", F.length("dep") == 3)
    .drop("hrmn")
    .dropDuplicates(["Num_Acc"]))

n_out = clean.count()
print("rows in:", n_in, "rows out:", n_out, "removed:", n_in - n_out)
clean.printSchema()
clean.write.mode("overwrite").parquet(f"s3a://{BUCKET}/silver/caract/")
print("written to s3a://" + BUCKET + "/silver/caract/")
