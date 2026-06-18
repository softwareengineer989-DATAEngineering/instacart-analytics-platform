from pathlib import Path
import duckdb
import logging

# --------------------------------------------------
# Logging
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# --------------------------------------------------
# Paths
# --------------------------------------------------


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT.parent
    / "datasets"
    / "instacart"

)

DB_PATH = (
    PROJECT_ROOT.parent
    / "data_lake"
    / "instacart_dev.duckdb"
)

logging.info(
    f"Database: {DB_PATH}"
)

logging.info(
    f"Dataset: {DATASET_PATH}"
)

# --------------------------------------------------
# Connection
# --------------------------------------------------

conn = duckdb.connect(str(DB_PATH))

# --------------------------------------------------
# Files
# --------------------------------------------------

files = {
    "raw_orders": "orders.csv",
    "raw_products": "products.csv",
    "raw_departments": "departments.csv",
    "raw_aisles": "aisles.csv",
    "raw_order_products_prior":
        "order_products__prior.csv",
    "raw_order_products_train":
        "order_products__train.csv"
}


# --------------------------------------------------
# Load Tables
# --------------------------------------------------

for table_name, file_name in files.items():
    file_path = DATASET_PATH / file_name

    logging.info(f"Loading {table_name}")

    conn.execute(f"""
    CREATE OR REPLACE TABLE
    {table_name}
    AS
    SELECT *
    FROM read_csv_auto(
    '{file_path.as_posix()}', HEADER=TRUE) 
""")

    count = conn.execute(
        f"""
        SELECT COUNT(*) 
        FROM {table_name}"""
    ).fetchone()[0]

    logging.info(
        f"{table_name}: {count:,} rows"
    )

conn.close()

logging.info(
    "RAW Layer Load Complete"
)