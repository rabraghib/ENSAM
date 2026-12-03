#!/bin/bash
# Submits streaming_app.py to Spark (local mode, 2 cores).
# Usage:  bash run.sh <step>      e.g.  bash run.sh 1
/opt/spark/bin/spark-submit \
  --master "local[2]" \
  --conf spark.jars.ivy=/tmp/.ivy2 \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 \
  /opt/spark-app/streaming_app.py "$@"
