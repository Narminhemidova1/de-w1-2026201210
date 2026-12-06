
import os
import statistics
import time

import pandas as pd


CSV_FILE = "sales_2026201210.csv"

# Mənbə məlumatlarını hazırla
df = pd.read_csv(CSV_FILE, dtype={"amount": "string"})
df["amount"] = pd.to_numeric(
    df["amount"].str.replace(",", ".", regex=False)
)

FORMATS = {
    "CSV": {
        "file": "benchmark.csv",
        "write": lambda path: df.to_csv(path, index=False),
        "read": lambda path: pd.read_csv(path),
        "amount": lambda path: pd.read_csv(path, usecols=["amount"]),
    },
    "JSONL": {
        "file": "benchmark.jsonl",
        "write": lambda path: df.to_json(
            path, orient="records", lines=True, force_ascii=False
        ),
        "read": lambda path: pd.read_json(path, lines=True),
        "amount": lambda path: pd.read_json(
            path, lines=True
        )[["amount"]],
    },
    "Parquet Snappy": {
        "file": "benchmark_snappy.parquet",
        "write": lambda path: df.to_parquet(
            path, compression="snappy", index=False
        ),
        "read": lambda path: pd.read_parquet(path),
        "amount": lambda path: pd.read_parquet(
            path, columns=["amount"]
        ),
    },
    "Parquet Zstd": {
        "file": "benchmark_zstd.parquet",
        "write": lambda path: df.to_parquet(
            path, compression="zstd", index=False
        ),
        "read": lambda path: pd.read_parquet(path),
        "amount": lambda path: pd.read_parquet(
            path, columns=["amount"]
        ),
    },
}


def measure(function, path):
    times = []

    for _ in range(3):
        start = time.perf_counter()
        function(path)
        end = time.perf_counter()

        times.append(end - start)

    return statistics.mean(times)


for name, settings in FORMATS.items():
    path = settings["file"]

    write_time = measure(settings["write"], path)
    full_read_time = measure(settings["read"], path)
    amount_read_time = measure(settings["amount"], path)
    size = os.path.getsize(path)

    print("\nFormat:", name)
    print("Size:", size, "bytes")
    print("Average write:", round(write_time, 4), "seconds")
    print("Average full read:", round(full_read_time, 4), "seconds")
    print("Average amount-only read:", round(amount_read_time, 4), "seconds")

    os.remove(path)

print("\nBenchmark completed.")
