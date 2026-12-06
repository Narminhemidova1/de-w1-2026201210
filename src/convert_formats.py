
import pandas as pd

csv_file = "sales_2026201210.csv"

# CSV faylını oxu
df = pd.read_csv(
    csv_file,
    dtype={"amount": "string"}
)

# Məbləğlərdə vergülü nöqtə ilə əvəz et
df["amount"] = pd.to_numeric(
    df["amount"].str.replace(",", ".", regex=False)
)

# JSON Lines formatı
df.to_json(
    "sales.jsonl",
    orient="records",
    lines=True,
    force_ascii=False
)

# Parquet - Snappy
df.to_parquet(
    "sales_snappy.parquet",
    compression="snappy",
    index=False
)

# Parquet - Zstd
df.to_parquet(
    "sales_zstd.parquet",
    compression="zstd",
    index=False
)

print("JSON Lines və Parquet faylları yaradıldı.")
print("Total rows:", len(df))
print("Columns:", list(df.columns))
print("Amount data type:", df["amount"].dtype)
