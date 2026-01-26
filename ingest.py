
import os
import pandas as pd
from sqlalchemy import create_engine

PG_USER = os.getenv("PG_USER", "root")
PG_PASSWORD = os.getenv("PG_PASSWORD", "root")
PG_HOST = os.getenv("PG_HOST", "pgdatabase")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_DB = os.getenv("PG_DB", "ny_db")

engine = create_engine(
    f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_DB}"
)

CSV_FILE_PATH = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv"
PARQUET_FILE_PATH = "https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet"

CSV_TABLE_NAME = "taxi_zone"
PARQUET_TABLE_NAME = "green_trip"

def ingest_dataframe(df, table_name):
    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

df_csv = pd.read_csv(CSV_FILE_PATH)
df_parquet = pd.read_parquet(PARQUET_FILE_PATH)

ingest_dataframe(df_csv, CSV_TABLE_NAME)
print(f"CSV data ingested into table '{CSV_TABLE_NAME}'")

ingest_dataframe(df_parquet, PARQUET_TABLE_NAME)
print(f"Parquet data ingested into table '{PARQUET_TABLE_NAME}'")


# df_csv.to_sql(
#     name=CSV_TABLE_NAME,
#     con=engine,
#     if_exists="replace",
#     index=False
# )

# print(f"CSV data ingested into table '{CSV_TABLE_NAME}'")

# # -----------------------------
# # Ingest Parquet
# # -----------------------------
# df_parquet = pd.read_parquet(PARQUET_FILE_PATH)

# df_parquet.to_sql(
#     name=PARQUET_TABLE_NAME,
#     con=engine,
#     if_exists="replace",
#     index=False
# )

# print(f"Parquet data ingested into table '{PARQUET_TABLE_NAME}'")
