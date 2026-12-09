import os
from pyspark.sql import SparkSession, functions as F

BUCKET = os.environ["S3_BUCKET"]

spark = (SparkSession.builder.appName("profile-caract")
    .config("spark.hadoop.fs.s3a.endpoint", "https://" + os.environ["AWS_S3_ENDPOINT"])
    .config("spark.hadoop.fs.s3a.access.key", os.environ["AWS_ACCESS_KEY_ID"])
    .config("spark.hadoop.fs.s3a.secret.key", os.environ["AWS_SECRET_ACCESS_KEY"])
    .config("spark.hadoop.fs.s3a.session.token", os.environ["AWS_SESSION_TOKEN"])
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .getOrCreate())

df = spark.read.csv(f"s3a://{BUCKET}/raw/caract-2025-reduced.csv",
                    header=True, sep=";", inferSchema=True)
df.printSchema()
print("total rows:", df.count())

# ---- Data quality profiling ----
n = df.count()

print("distinct Num_Acc:", df.select("Num_Acc").distinct().count())
print("fully duplicated rows:", n - df.dropDuplicates().count())

print("null count per column:")
df.select([F.sum(F.col(c).isNull().cast("int")).alias(c) for c in df.columns]).show(truncate=False)

print("empty or blank strings (dep, com, lat, long):")
df.select([F.sum((F.trim(F.col(c)) == "").cast("int")).alias(c) for c in ["dep", "com", "lat", "long"]]).show()

print("hrmn range:")
df.select(F.min("hrmn"), F.max("hrmn")).show(truncate=False)

print("out of range jour / mois:")
print("jour outside 1..31:", df.filter(~F.col("jour").between(1, 31)).count())
print("mois outside 1..12:", df.filter(~F.col("mois").between(1, 12)).count())

print("sample lat/long:")
df.select("dep", "lat", "long").show(15, truncate=False)

print("distinct dep values:")
df.groupBy("dep").count().orderBy("dep").show(120)
