# ==========================================================
# Lab 3 - Kafka producer: simulated clickstream   (STARTER)
#
# Usage, from the host:
#   docker compose exec producer python kafka_producer.py
# ==========================================================
import json
import random
import time

from kafka import KafkaProducer

TOPIC = "user-events"
EVENTS_PER_SECOND = 2
LATE_PROBABILITY = 0.10          # 10% of the events arrive "late"

ACTIONS = ["view", "click", "add_to_cart", "purchase"]
WEIGHTS = [0.60, 0.25, 0.10, 0.05]
PAGES = ["home", "search", "product", "cart", "checkout"]

# TODO A: create the KafkaProducer
#   - bootstrap_servers = "kafka:29092"
#   - key_serializer   : turn the key into bytes   -> str(k).encode("utf-8")
#   - value_serializer : turn a dict into JSON bytes -> json.dumps(v).encode("utf-8")
producer = KafkaProducer(
    bootstrap_servers="kafka:29092",
    key_serializer=lambda key: str(key).encode("utf-8"),
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)

print(f"Sending events to topic '{TOPIC}' (Ctrl+C to stop)...")
try:
    while True:
        event_time = int(time.time())
        tag = ""
        if random.random() < LATE_PROBABILITY:
            delay = random.randint(20, 90)
            event_time -= delay          # event happened in the past
            tag = f"   <-- LATE by {delay}s"

        # TODO B: build the event (a Python dict) with 4 fields:
        #   "user_id"    : random integer between 1 and 5
        #   "action"     : random.choices(ACTIONS, weights=WEIGHTS)[0]
        #   "page"       : random choice in PAGES
        #   "event_time" : the variable event_time computed above
        event = {
            "user_id": random.randint(1, 5),
            "action": random.choices(ACTIONS, weights=WEIGHTS)[0],
            "page": random.choice(PAGES),
            "event_time": event_time,
        }

        # TODO C: send the event to TOPIC, using the user_id as the key
        producer.send(TOPIC, key=event["user_id"], value=event)

        print("Sent:", event, tag)
        time.sleep(1 / EVENTS_PER_SECOND)
except KeyboardInterrupt:
    print("Stopping producer.")
finally:
    producer.flush()
    producer.close()
