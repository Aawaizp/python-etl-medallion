CREATE TABLE IF NOT EXISTS gold_superstore_summary (
    region          VARCHAR(50),
    category        VARCHAR(50),
    sub_category    VARCHAR(50),
    total_sales     NUMERIC(14,2),
    total_profit    NUMERIC(14,2),
    total_quantity  INT,
    loss_count      INT,
    load_date       TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
