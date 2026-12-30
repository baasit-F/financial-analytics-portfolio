"""Load a project's data into SQLite and run its SQL files in order.

    python run_sql.py 1-income-verification
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd

# Which data file fills which table
TABLES = {
    "1-income-verification": {"loans": "loans.csv"},
    "2-customer-validation": {"applications": "applications.csv"},
    "3-fraud-analysis": {"sales_reports": "sales_reports.csv"},
    "4-risk-projections": {"bank_failures": "bank_failures.csv"},
    "5-pricing": {"transactions": "transactions.csv.gz", "products": "products.csv"},
}


def load(project):
    """Create the tables, copy in the columns each one asks for, then build the small tables."""
    folder = Path(__file__).parent / project
    db = sqlite3.connect(":memory:")
    db.executescript(next((folder / "sql").glob("*_1_create_table.sql")).read_text())
    for table, file in TABLES[project].items():
        columns = [row[1] for row in db.execute(f"PRAGMA table_info({table})")]
        pd.read_csv(folder / "data" / file, usecols=columns)[columns].to_sql(table, db, if_exists="append", index=False)
    for path in (folder / "sql").glob("*_3_small_tables.sql"):
        db.executescript(path.read_text())
    return db


def main_result(project):
    """The answer from the main query, so the Python can check itself against it."""
    path = next((Path(__file__).parent / project / "sql").glob("*_4_main_query.sql"))
    return pd.read_sql_query(queries(path)[0], load(project))


def queries(path):
    """A file can hold more than one query. Each ends with a semicolon."""
    lines = [line for line in path.read_text().splitlines() if not line.strip().startswith("--")]
    return [q for q in "\n".join(lines).split(";") if q.strip()]


if __name__ == "__main__":
    pd.set_option("display.width", 200, "display.max_columns", 20)
    for project in sys.argv[1:] or TABLES:
        db = load(project)
        for path in sorted((Path(__file__).parent / project / "sql").glob("*_[2-9]_*.sql")):
            if "small_tables" in path.name:
                continue
            print(f"\n{project} / {path.name}")
            for query in queries(path):
                print(pd.read_sql_query(query, db).to_string(index=False))
