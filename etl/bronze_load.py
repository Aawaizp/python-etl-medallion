import pandas as pd
from sqlalchemy import create_engine
from config.db_config import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME
import os


def load_bronze_sales(csv_path):
    engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    df = pd.read_csv(csv_path)

    # normalize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    df["source_file"] = os.path.basename(csv_path)

    df.to_sql(
        "bronze_superstore_sales",
        engine,
        if_exists="append",
        index=False
    )

    print("✅ Bronze load completed")


if __name__ == "__main__":
    load_bronze_sales("Data\\RAW\\SampleSuperstore.csv")
