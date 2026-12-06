# Week 1 — Data Engineering Report

**Student ID:** M2026201210  
**Project:** Python Data Engineering — Week 1

## 1. Environment

- Operating System: Windows
- Python: 3.10.7
- pandas: 2.3.3
- PyArrow: 25.0.1
- DuckDB: 1.5.6

## 2. Dataset

The dataset was generated using `gen_w1.py` with the numeric student ID `2026201210`.

- Total rows: 981,990
- Categories: 6
- Stores: 4
- Total category-store combinations: 24
- Original CSV size: 42,734,445 bytes (42.73 MB)

The store field contains values such as `"Bakı, Nərimanov"`. Since this field contains a comma, the CSV writer stores it inside double quotes. The CSV parser recognizes the quoted value as one field, so the comma does not shift the following columns.

## 3. CSV Processing

The CSV file was processed row by row using Python's built-in `csv` module without pandas.

Results:

- Total rows processed: 981,990
- Normalized amount values: 2,908
- Invalid numeric rows: 0
- Aggregation groups: 24
- Peak memory in the selected run: 84,904 bytes

The `Decimal` type was used for accurate monetary aggregation.

The 2,908 normalized values represent approximately 0.296% of the dataset. They contained comma decimal separators, which were replaced with dots before numeric conversion.

No rows were discarded. All 981,990 rows were included in the processing, and normalization allowed all monetary values to be included in the aggregation.

## 4. File Format Conversion

The dataset was converted into JSON Lines and two Parquet formats.

| Format | File size (bytes) | File size (MB) |
|---|---:|---:|
| CSV | 42,734,445 | 42.73 |
| JSON Lines | 91,337,697 | 91.34 |
| Parquet Snappy | 7,897,780 | 7.90 |
| Parquet Zstd | 4,865,635 | 4.87 |

Zstd produced the smallest file among the tested formats.

## 5. Benchmark Results

Each benchmark was repeated three times, and the average execution time was calculated.

| Format | Write (s) | Full read (s) | Amount-only read (s) |
|---|---:|---:|---:|
| CSV | 3.0661 | 0.5975 | 0.3772 |
| JSON Lines | 1.6730 | 3.1637 | 3.1030 |
| Parquet Snappy | 0.3713 | 0.1560 | 0.0119 |
| Parquet Zstd | 0.3743 | 0.1313 | 0.0117 |

Parquet formats performed better in the measured read operations. Zstd provided the smallest file and the fastest full read in this benchmark run.

## 6. Pandas and DuckDB Aggregation Comparison

Pandas was tested using `chunksize=100000`. DuckDB was used to aggregate the CSV data.

| Metric | Pandas | DuckDB |
|---|---:|---:|
| Execution time (s) | 2.4946 | 0.1426 |
| Peak memory (bytes) | 29,234,748 | 8,444 |
| Groups | 24 | 24 |

Both implementations produced matching results:

- Differences: 0
- All results match: True

DuckDB was faster in this test.

Memory measurements were collected using `tracemalloc`; they represent traced Python memory allocations and may not include all native allocations.

## 7. Additional Analysis Tools

### cProfile

The `cProfile` tool was used to inspect execution time.

Selected run results:

- Total execution time: 10.942 seconds
- Function calls: 7,875,961
- `read_sales()` cumulative time: 6.962 seconds
- `csv.__next__()` cumulative time: 6.546 seconds

The results show that reading CSV rows is a major part of the processing time.

### DuckDB DESCRIBE

The Parquet schema was inspected using DuckDB's `DESCRIBE` statement.

Detected columns:

- `id`: BIGINT
- `category`: VARCHAR
- `store`: VARCHAR
- `amount`: DOUBLE
- `sold_at`: VARCHAR

## 8. Conclusion

The assignment demonstrated row-by-row CSV processing, numeric normalization, aggregation, memory measurement, file format conversion, benchmarking, and comparison of Pandas and DuckDB.

Based on the measured results, Parquet Zstd was the most suitable format when storage size and read performance were considered. DuckDB was faster than Pandas in the tested aggregation task.

All results in this report are based on the generated dataset for student ID M2026201210.