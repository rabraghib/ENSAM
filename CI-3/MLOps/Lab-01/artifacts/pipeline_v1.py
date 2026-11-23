import hashlib, urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
RAW = Path('data/raw')
SEED = 42
SAMPLE_N = 200000
KEEP = ['VendorID', 'tpep_pickup_datetime', 'tpep_dropoff_datetime', 'passenger_count', 'trip_distance', 'RatecodeID', 'PULocationID', 'DOLocationID', 'payment_type', 'fare_amount', 'tip_amount', 'total_amount']
BASE_URL = 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{ym}.parquet'
ROWS_IN_FILE = {}
def month_bounds(ym):
    start = pd.Timestamp(ym + "-01"); return start, start + pd.offsets.MonthBegin(1)


def download_month(ym):
    path = RAW / f"yellow_tripdata_{ym}.parquet"
    if not path.exists():
        print(f"downloading {ym} ..."); urllib.request.urlretrieve(BASE_URL.format(ym=ym), path)
    return path


def load_month(ym, n=SAMPLE_N):
    path = download_month(ym); names = pq.ParquetFile(path).schema.names
    df = pd.read_parquet(path, columns=[c for c in KEEP if c in names])
    ROWS_IN_FILE[ym] = len(df)
    if n and len(df) > n: df = df.sample(n, random_state=SEED)
    return df.sort_values("tpep_pickup_datetime").reset_index(drop=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()


def make_rules(ym, R):
    start, end = month_bounds(ym)
    minutes = lambda d: (d.tpep_dropoff_datetime - d.tpep_pickup_datetime).dt.total_seconds() / 60
    return {
        # name: (function that returns a boolean Series, True = VALID row,  max tolerated violation rate)
        "dropoff after pickup": (lambda d: d.tpep_dropoff_datetime > d.tpep_pickup_datetime, 0.001),
        "pickup inside file month": (lambda d: d.tpep_pickup_datetime.ge(start) & d.tpep_pickup_datetime.lt(end), 0.001),
        "duration in range": (lambda d: minutes(d).between(R["MIN_DURATION"], R["MAX_DURATION"]), .01),
        "distance in range": (lambda d: d.trip_distance.between(R["MIN_DISTANCE"], R["MAX_DISTANCE"]), .01),
        "speed in range": (lambda d: (60 * d.trip_distance / minutes(d).where(minutes(d).gt(0))).between(0, R["MAX_SPEED"]), .001),
        "positive fare": (lambda d: np.isfinite(d.fare_amount) & d.fare_amount.gt(R["MIN_FARE"]), .01),
        "passenger valid or missing": (lambda d: d.passenger_count.isna() | (d.passenger_count.between(R["PAX_MIN"], R["PAX_MAX"]) & d.passenger_count.mod(1).eq(0)), .001),
        "pickup location 1..265": (lambda d: d.PULocationID.isin(range(1, 266)), .001),
        "dropoff location 1..265": (lambda d: d.DOLocationID.isin(range(1, 266)), .001),
        "documented payment": (lambda d: d.payment_type.isin(range(7)), .001),
        "documented vendor": (lambda d: d.VendorID.isin([1, 2, 6, 7]), .001),
        "documented rate or missing": (lambda d: d.RatecodeID.isna() | d.RatecodeID.isin([1, 2, 3, 4, 5, 6, 99]), .001),
        "passenger present": (lambda d: d.passenger_count.notna(), .10),
        # TODO: add one rule for each finding of your EDA:
        #   duration range, distance range, speed, fare, passenger_count (valid OR missing), location ids 1..265,
        #   payment_type in the documented codes, and a null-rate rule: passenger_count.notna() with tolerance 0.10
    }


def validate(df, ym, R):
    rows = []
    for name, (fn, max_rate) in make_rules(ym, R).items():
        valid = fn(df).fillna(False); v = int((~valid).sum()); rate = v / len(df)
        rows.append((name, v, round(rate * 100, 3), round(max_rate * 100, 3), "PASS" if rate <= max_rate else "FAIL"))
    return pd.DataFrame(rows, columns=["rule", "violations", "rate_%", "max_rate_%", "status"])


def clean(df, ym, R):
    d = df[[c for c in KEEP if c in df.columns]].copy(); start, end = month_bounds(ym); log = []   # only raw columns: EDA helper columns must not leak in
    d["duration_min"] = (d.tpep_dropoff_datetime - d.tpep_pickup_datetime).dt.total_seconds() / 60
    steps = [("pickup inside file month", lambda x: x.tpep_pickup_datetime.ge(start) & x.tpep_pickup_datetime.lt(end)),
             ("duration in range",        lambda x: x.duration_min.between(R["MIN_DURATION"], R["MAX_DURATION"])),
             ("distance in range", lambda x: x.trip_distance.between(R["MIN_DISTANCE"], R["MAX_DISTANCE"])),
             ("speed in range", lambda x: (60 * x.trip_distance / x.duration_min).between(0, R["MAX_SPEED"])),
             ("positive fare", lambda x: np.isfinite(x.fare_amount) & x.fare_amount.gt(R["MIN_FARE"])),
             ("valid locations", lambda x: x.PULocationID.isin(range(1, 266)) & x.DOLocationID.isin(range(1, 266))),
             ("documented payment", lambda x: x.payment_type.isin(range(7))),
             ("documented vendor", lambda x: x.VendorID.isin([1, 2, 6, 7])),
             ("documented rate or missing", lambda x: x.RatecodeID.isna() | x.RatecodeID.isin([1, 2, 3, 4, 5, 6, 99])),
             # TODO: add steps for distance, speed (compute it after the duration filter!), and fare
            ]
    for name, fn in steps:
        before = len(d); d = d[fn(d).fillna(False)]; log.append((name, before - len(d)))
    # TODO: set passenger_count outside [PAX_MIN, PAX_MAX] to NaN (keep the row)
    # TODO: add pickup_hour, pickup_dow (0=Mon) and pickup_day (day of month) columns
    d = d.copy()
    invalid_pax = d.passenger_count.notna() & ~(d.passenger_count.between(R["PAX_MIN"], R["PAX_MAX"]) & d.passenger_count.mod(1).eq(0))
    pax_fixed = int(invalid_pax.sum())
    d.loc[invalid_pax, "passenger_count"] = np.nan
    log.append((f"passenger_count set to missing: {pax_fixed}", 0))
    d["pickup_hour"] = d.tpep_pickup_datetime.dt.hour
    d["pickup_dow"] = d.tpep_pickup_datetime.dt.dayofweek
    d["pickup_day"] = d.tpep_pickup_datetime.dt.day
    return d.reset_index(drop=True), pd.DataFrame(log, columns=["step", "rows_dropped"])
