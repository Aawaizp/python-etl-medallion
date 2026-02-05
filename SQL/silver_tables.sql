CREATE TABLE IF NOT EXISTS silver_superstore_sales (
    ship_mode     VARCHAR(50),
    segment       VARCHAR(50),
    country       VARCHAR(50),
    city          VARCHAR(100),
    state         VARCHAR(100),
    postal_code   VARCHAR(20),
    region        VARCHAR(50),
    category      VARCHAR(50),
    sub_category  VARCHAR(50),
    sales         NUMERIC(12,2),
    quantity      INTEGER,
    discount      NUMERIC(5,2),
    profit        NUMERIC(12,2),
    load_date     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
