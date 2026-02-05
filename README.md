# Python ETL Pipeline - Medallion Architecture

A **Data Engineering ETL pipeline** built with **Python, Pandas, and PostgreSQL**, implementing the **Medallion Architecture** (Bronze → Silver → Gold) to process retail sales data.

---

## 🚀 Project Overview

**Data Flow:**
```
Raw CSV Data → Bronze Layer → Silver Layer → Gold Layer
```

This pipeline demonstrates how raw data is ingested, cleaned, transformed, and aggregated following industry best practices.

---

## 🛠 Tech Stack

- **Python** - Core programming language
- **Pandas** - Data manipulation & transformation
- **PostgreSQL** - Database storage
- **SQLAlchemy** - Database connectivity
- **SQL** - Query & schema management
- **Git & GitHub** - Version control

---

## 📊 Architecture Layers

### 🟤 Bronze Layer
- **Purpose**: Raw data storage
- **Source**: `SampleSuperstore.csv`
- **Operations**:
  - Store data as-is
  - Add metadata: `ingestion_date`, `source_file`

### ⚪ Silver Layer
- **Purpose**: Clean & standardized data
- **Transformations**:
  - Trim text columns
  - Convert to proper data types
  - Remove technical columns
  - Data validation

### 🟡 Gold Layer
- **Purpose**: Business-ready analytics
- **Calculations**:
  - `total_sales = sales × quantity`
  - `is_loss` flag for negative profit
- **Aggregations**:
  - Total sales, profit, quantity
  - Loss count
- **Grouped by**: Region, Category, Sub-category

---

## 📁 Project Structure

```
python-etl-medallion/
│
├── config/
│   └── db_config.py           # Database credentials
│
├── data/
│   └── SampleSuperstore.csv   # Source dataset
|
|
├── sql/
│   ├── create_bronze_table.sql
│   ├── create_silver_table.sql
│   └── create_gold_table.sql
│
└── etl/
    ├── bronze_load.py         # Bronze ETL
    ├── silver_transform.py    # Silver ETL
    └── gold_aggregate.py      # Gold ETL
```

---

## ▶️ How to Run

### 1. Setup Database
```bash
# Create tables
psql -U postgres -d your_database -f sql/create_bronze_table.sql
psql -U postgres -d your_database -f sql/create_silver_table.sql
psql -U postgres -d your_database -f sql/create_gold_table.sql
```

### 2. Configure Database
Update `config/db_config.py` with your credentials:
```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'etl_medallion',
    'user': 'your_username',
    'password': 'your_password'
}
```

### 3. Run Pipeline
```bash
# Execute in order
python scripts/bronze_load.py
python scripts/silver_transform.py
python scripts/gold_aggregate.py
```

---

## 📈 Dataset

**Source**: [Kaggle - Sample Superstore](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

Contains retail sales transaction data with ~10,000 rows including:
- Order details (ID, dates, shipping)
- Customer information
- Product details (category, sub-category)
- Sales metrics (sales, quantity, discount, profit)

---

## 🎯 Key Learnings

✅ **Medallion Architecture** - Bronze-Silver-Gold pattern  
✅ **Python ETL Development** - Building data pipelines  
✅ **Data Quality Management** - Cleaning vs business logic  
✅ **PostgreSQL Integration** - Database operations with Pandas  
✅ **Real-world Data Engineering** - Industry-standard practices

---

## 📦 Requirements

```
Python 3.8+
pandas
sqlalchemy
psycopg2-binary
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 📝 License

MIT License - feel free to use this project for learning and portfolio purposes.

---

## 🤝 Contributing

Contributions welcome! Fork the repo and submit a pull request.

---

**⭐ Star this repo if you find it helpful!**