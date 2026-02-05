import pandas as pd
from sqlalchemy import create_engine
from config.db_config import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME


engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

query = "SELECT * FROM bronze_superstore_sales"

df_bronze = pd.read_sql(query, engine)

print(df_bronze.head())
print(df_bronze.info())
print(df_bronze.isnull().sum())


text_cols = ['ship_mode', 'segment', 'country', 'city', 'state', 'region', 'category', 'sub_category']
for col in text_cols:
    df_bronze[col] = df_bronze[col].str.strip()


df_bronze['sales'] = pd.to_numeric(df_bronze['sales'], errors='coerce').astype(float)
df_bronze['quantity'] = pd.to_numeric(df_bronze['quantity'], errors='coerce').astype(int)
df_bronze['discount'] = pd.to_numeric(df_bronze['discount'], errors='coerce').astype(float)
df_bronze['profit'] = pd.to_numeric(df_bronze['profit'], errors='coerce').astype(float)
print(df_bronze.info())



df_bronze.drop(columns=['ingestion_date','source_file'], inplace=True)

def load_silver():
    df_silver = df_bronze.copy()
    df_silver.to_sql(
        "silver_superstore_sales",
        engine,
    if_exists="replace",
    index=False)

try:
    load_silver()
except Exception as e:
    print("❌ Silver load failed:", e)


print('✅ Silver transformation completed')