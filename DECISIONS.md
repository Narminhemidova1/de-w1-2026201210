# Week 1 — Technical Decisions

**Student ID:** M2026201210

## Decision 1: Row-by-row CSV processing

**Chosen option:** Python built-in `csv` module with row-by-row processing and `Decimal`.

**Rejected alternative:** Loading the entire CSV file into pandas for the initial processing task.

**Reason:** The dataset contains 981,990 rows. Row-by-row processing allowed aggregation without loading the complete dataset into a pandas DataFrame. The measured peak Python memory usage was 84,904 bytes.

## Decision 2: Parquet Zstd as the preferred storage format

**Chosen option:** Parquet with Zstd compression.

**Rejected alternatives:** CSV, JSON Lines, and Parquet Snappy.

**Reason:** Zstd produced the smallest file at 4,865,635 bytes. In the selected benchmark run, its full read time was 0.1313 seconds. Snappy was also efficient, but its file size was 7,897,780 bytes.

## Decision 3: DuckDB for aggregation

**Chosen option:** DuckDB.

**Rejected alternative:** Pandas with chunksize=100000.

**Reason:** In the measured comparison, DuckDB completed aggregation in 0.1426 seconds, while Pandas took 2.4946 seconds. DuckDB's measured peak traced memory was 8,444 bytes, compared with 29,234,748 bytes for Pandas. Both produced 24 groups with matching results.

## Decision 4: Three-run average for benchmarking

**Chosen option:** Repeat each benchmark three times and calculate the average.

**Rejected alternative:** Relying on a single execution.

**Reason:** Execution times can vary between runs. Using the average provides a more representative comparison of the tested formats.