import os
from pyspark.sql import SparkSession, functions as F

BUCKET = os.environ["S3_BUCKET"]
spark = (SparkSession.builder.appName("profile-caract-2")
    .config("spark.hadoop.fs.s3a.endpoint", "https://" + os.environ["AWS_S3_ENDPOINT"])
    .config("spark.hadoop.fs.s3a.access.key", os.environ["AWS_ACCESS_KEY_ID"])
    .config("spark.hadoop.fs.s3a.secret.key", os.environ["AWS_SECRET_ACCESS_KEY"])
    .config("spark.hadoop.fs.s3a.session.token", os.environ["AWS_SESSION_TOKEN"])
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .getOrCreate())

df = spark.read.csv(f"s3a://{BUCKET}/raw/caract-2025-reduced.csv",
                    header=True, sep=";", inferSchema=True)

print("lat with leading/trailing space:", df.filter(F.col("lat") != F.trim(F.col("lat"))).count())
print("long with leading/trailing space:", df.filter(F.col("long") != F.trim(F.col("long"))).count())
print("lat with comma:", df.filter(F.col("lat").contains(",")).count())
print("long with comma:", df.filter(F.col("long").contains(",")).count())

conv = (df.withColumn("lat_d", F.regexp_replace(F.trim("lat"), ",", ".").cast("double"))
          .withColumn("long_d", F.regexp_replace(F.trim("long"), ",", ".").cast("double")))
print("lat not convertible:", conv.filter(F.col("lat_d").isNull()).count())
print("long not convertible:", conv.filter(F.col("long_d").isNull()).count())
print("lat/long both zero:", conv.filter((F.col("lat_d") == 0) & (F.col("long_d") == 0)).count())
print("lat outside -90..90 or long outside -180..180:",
      conv.filter(~F.col("lat_d").between(-90, 90) | ~F.col("long_d").between(-180, 180)).count())
print("an different from 2025:", df.filter(F.col("an") != 2025).count())
print("com length distribution:")
df.groupBy(F.length("com").alias("len_com")).count().show()
print("overseas rows (dep length 3):", df.filter(F.length("dep") == 3).count())
