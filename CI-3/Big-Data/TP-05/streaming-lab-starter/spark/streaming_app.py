# ==========================================================
# Lab 3 - Spark Structured Streaming and Kafka  
#
# Usage, from the host:
#   docker compose exec spark bash run.sh <step>
#   <step> = 1 | 2 | 3 | 4 | 5 | read
# ==========================================================
import sys

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, window
from pyspark.sql.types import (IntegerType, LongType, StringType,
                               StructField, StructType)

KAFKA_BOOTSTRAP = "kafka:29092"     # internal Kafka address (Docker network)
TOPIC = "user-events"
OUTPUT_DIR = "/opt/spark-app/output/events"
CHECKPOINT_DIR = "/opt/spark-app/checkpoints/events"

spark = (SparkSession.builder
         .appName("Lab3-StructuredStreaming")
         # small data -> few shuffle partitions (default 200 is far too many)
         .config("spark.sql.shuffle.partitions", "2")
         .getOrCreate())
spark.sparkContext.setLogLevel("WARN")

# TODO 3: complete the schema of the JSON messages sent by the producer
#   user_id: integer | action: string | page: string | event_time: long
EVENT_SCHEMA = StructType([
    StructField("user_id", IntegerType()),
    StructField("action", StringType()),
    StructField("page", StringType()),
    StructField("event_time", LongType()),
])


# ----------------------------------------------------------
# Source: Kafka topic -> unbounded DataFrame
# ----------------------------------------------------------
def read_kafka():
    # TODO 1: read the topic as a stream
    #   format "kafka", options: kafka.bootstrap.servers, subscribe,
    #   startingOffsets = "latest"
    return (
        spark.readStream
        .format("kafka")
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP)
        .option("subscribe", TOPIC)
        .option("startingOffsets", "latest")
        .load()
    )


def parse_events():
    """Kafka binary value -> JSON string -> typed columns."""
    # TODO 4: 1) cast "value" to string, 2) parse it with from_json and
    #         EVENT_SCHEMA (alias "e"), 3) flatten with select("e.*"),
    #         4) cast "event_time" (seconds) to a timestamp
    return (
        read_kafka()
        .select(from_json(col("value").cast("string"), EVENT_SCHEMA).alias("e"))
        .select("e.*")
        .withColumn("event_time", col("event_time").cast("timestamp"))
    )


# ----------------------------------------------------------
# STEP 1 - Look at the raw Kafka records
# ----------------------------------------------------------
def step1_raw():
    raw = read_kafka()
    raw.printSchema()
    # TODO 2: key and value are binary -> CAST them AS STRING
    records = raw.selectExpr(
        "CAST(key AS STRING) AS key",
        "CAST(value AS STRING) AS value",
        "topic",
        "partition",
        "offset",
        "timestamp",
    )
    return (records.writeStream
            .format("console")
            .outputMode("append")
            .option("truncate", False)
            .trigger(processingTime="5 seconds")
            .start())


# ----------------------------------------------------------
# STEP 2 - Parse JSON + stateless transformations
# ----------------------------------------------------------
def step2_parse():
    events = parse_events()
    # TODO 5: keep only the events whose action is NOT "view" and select
    #         event_time, user_id, action, page
    interesting = (
        events
        .filter(col("action") != "view")
        .select("event_time", "user_id", "action", "page")
    )
    return (interesting.writeStream
            .format("console")
            .outputMode("append")
            .option("truncate", False)
            .trigger(processingTime="5 seconds")
            .start())


# ----------------------------------------------------------
# STEP 3 - Stateful aggregation (running count per action)
# ----------------------------------------------------------
def step3_count():
    events = parse_events()
    # TODO 6: count the events per action, sorted by count (descending)
    counts = (
        events
            # .groupBy("action")
            .groupBy("user_id", "action")
            .count()
            .orderBy(col("count").desc())
    )
    return (counts.writeStream
            .format("console")
            .outputMode("complete")
            .trigger(processingTime="5 seconds")
            .start())


# ----------------------------------------------------------
# STEP 4 - Event-time windows + watermark
# ----------------------------------------------------------
def step4_windows():
    events = parse_events()
    # TODO 7: 1) watermark of 30 seconds on event_time
    #         2) group by a 30-second tumbling window AND action, count
    #         3) select window.start, window.end, action, count
    windowed = (
        events
            .withWatermark("event_time", "30 seconds")
            .groupBy(window(col("event_time"), "30 seconds"), col("action"))
            .count()
            .select(
                col("window.start").alias("window_start"),
                col("window.end").alias("window_end"),
                "action",
                "count",
            )
    )
    return (windowed.writeStream
            .format("console")
            .outputMode("append")
            .option("truncate", False)
            .trigger(processingTime="5 seconds")
            .start())


# ----------------------------------------------------------
# STEP 5 - File sink + checkpoint (fault tolerance)
# ----------------------------------------------------------
def step5_sink():
    events = parse_events()
    # TODO 8: write the events as Parquet files into OUTPUT_DIR, with a
    #         checkpointLocation, in append mode, every 10 seconds
    return (
        events.writeStream
        .format("parquet")
        .option("path", OUTPUT_DIR)
        .option("checkpointLocation", CHECKPOINT_DIR)
        .outputMode("append")
        .trigger(processingTime="10 seconds")
        .start()
    )


def read_output():
    """Batch (not streaming!) read of what step 5 wrote."""
    df = spark.read.parquet(OUTPUT_DIR)
    print("Total events stored:", df.count())
    df.groupBy("action").count().orderBy("action").show()
    df.orderBy(col("event_time").desc()).show(5, truncate=False)


STEPS = {"1": step1_raw, "2": step2_parse, "3": step3_count,
         "4": step4_windows, "5": step5_sink}

if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "1"
    if step == "read":
        read_output()
        spark.stop()
    else:
        query = STEPS[step]()
        query.awaitTermination()
