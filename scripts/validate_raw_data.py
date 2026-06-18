from pathlib import Path
import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DB_PATH = (
    PROJECT_ROOT.parent
    / "data_lake"
    / "instacart_dev.duckdb"
)

conn = duckdb.connect(str(DB_PATH))

tables = [
    "raw_orders",
    "raw_products",
    "raw_departments",
    "raw_aisles",
    "raw_order_products_prior",
    "raw_order_products_train"
]

for table in tables:

    count = conn.execute(
        f"""
        SELECT COUNT(*)
        FROM {table}
        """
    ).fetchone()[0]

    print(
        f"{table}: {count:,}"
    )

conn.close()