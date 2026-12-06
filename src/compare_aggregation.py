
import time
import tracemalloc

import pandas as pd
import duckdb


CSV_FILE = "sales_2026201210.csv"
CHUNK_SIZE = 100_000


# Pandas chunksize ilə aqreqasiya
def pandas_aggregation():
    totals = {}

    for chunk in pd.read_csv(
        CSV_FILE,
        chunksize=CHUNK_SIZE,
        dtype={"amount": "string"}
    ):
        chunk["amount"] = pd.to_numeric(
            chunk["amount"].str.replace(",", ".", regex=False)
        )

        grouped = chunk.groupby(
            ["category", "store"]
        )["amount"].sum()

        for key, value in grouped.items():
            totals[key] = totals.get(key, 0) + value

    return totals


# DuckDB ilə aqreqasiya
def duckdb_aggregation():
    connection = duckdb.connect()

    query = f"""
        SELECT
            category,
            store,
            SUM(TRY_CAST(REPLACE(amount, ',', '.') AS DOUBLE)) AS total_amount
        FROM read_csv(
            '{CSV_FILE}',
            all_varchar = true
        )
        GROUP BY category, store
        ORDER BY category, store
    """

    result = connection.execute(query).fetchall()
    connection.close()

    return {
        (row[0], row[1]): row[2]
        for row in result
    }


# Ölçmə funksiyası
def measure(function):
    tracemalloc.start()
    start = time.perf_counter()

    result = function()

    end = time.perf_counter()
    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return result, end - start, peak_memory


# Pandas nəticəsi
pandas_result, pandas_time, pandas_memory = measure(
    pandas_aggregation
)

print("PANDAS CHUNKSIZE")
print("Time:", round(pandas_time, 4), "seconds")
print("Peak memory:", pandas_memory, "bytes")
print("Groups:", len(pandas_result))


# DuckDB nəticəsi
duckdb_result, duckdb_time, duckdb_memory = measure(
    duckdb_aggregation
)

print("\nDUCKDB")
print("Time:", round(duckdb_time, 4), "seconds")
print("Peak memory:", duckdb_memory, "bytes")
print("Groups:", len(duckdb_result))


# Nəticələrin müqayisəsi
print("\nRESULT COMPARISON")

if len(pandas_result) == len(duckdb_result):
    print("Group counts match.")
else:
    print("Group counts do not match.")

differences = []

for key in pandas_result:
    if abs(pandas_result[key] - duckdb_result.get(key, 0)) > 0.01:
        differences.append(key)

print("Different groups:", len(differences))
print("All results match:", len(differences) == 0)
