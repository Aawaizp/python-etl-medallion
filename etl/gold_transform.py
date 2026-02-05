import pandas as pd
from sqlalchemy import create_engine

from config.db_config import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME


engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

query = "SELECT * FROM silver_superstore_sales"

df_silver  = pd.read_sql(query, engine)
print(df_silver.head(10))

df_silver['total_sales'] = df_silver['sales'] * df_silver['quantity']
df_silver['is_loss'] = df_silver['profit'] < 0


df_gold = (
    df_silver
    .groupby(['region', 'category', 'sub_category'])
    .agg(
        total_sales=('total_sales', 'sum'),
        total_profit=('profit', 'sum'),
        total_quantity=('quantity', 'sum'),
        loss_count=('is_loss', 'sum')
    )
    .reset_index()
)
df_gold.head(10)


def load_gold():
     df_gold.to_sql(
        "gold_superstore_summary",
        engine,
        if_exists="append",
        index=False
    )
try:
    load_gold()
except Exception as e:
    print("❌ Gold load failed:", e)
print("✅ Gold transformation completed")
