CREATE TABLE IF NOT EXISTS bronze_superstore_sales (
    ship_mode      TEXT,
    segment        TEXT,
    country        TEXT,
    city           TEXT,
    state          TEXT,
    postal_code    TEXT,
    region         TEXT,
    category       TEXT,
    sub_category   TEXT,
    sales          TEXT,
    quantity       TEXT,
    discount       TEXT,
    profit         TEXT,

    ingestion_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_file    TEXT
);
