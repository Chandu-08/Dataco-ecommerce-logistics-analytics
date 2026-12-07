"""Exercise the normal SQL Server and Python entry points with invented data."""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = "__DATACO_DATABASE__"
# The Python fixture omits 26 fields that the source-shaped importer expects.
# All of them are blank in the temporary fixture, including personal fields.
EXTRA_ORDER_FIELDS = (
    "Type", "Sales per customer", "Customer City", "Customer Country", "Customer Email",
    "Customer Fname", "Customer Lname", "Customer Password", "Customer Segment",
    "Customer State", "Customer Street", "Customer Zipcode", "Department Id",
    "Department Name", "Latitude", "Longitude", "Order City", "Order State",
    "Order Zipcode", "Order Item Cardprod Id", "Order Item Discount Rate",
    "Product Category Id", "Product Description", "Product Image", "Product Price",
    "Product Status",
)


def write_fixtures(directory):
    orders = directory / "synthetic_orders_full.csv"
    logs = directory / "synthetic_access_logs.csv"
    with (ROOT / "demo/synthetic_orders.csv").open(newline="", encoding="latin1") as source:
        reader = csv.DictReader(source)
        columns = [*reader.fieldnames, *EXTRA_ORDER_FIELDS]
        with orders.open("w", newline="", encoding="latin1") as output:
            writer = csv.DictWriter(output, fieldnames=columns)
            writer.writeheader()
            writer.writerows(reader)
    with logs.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Category", "Date", "Month", "Hour", "Department", "ip", "url"])
        writer.writerows([
            ["Demo Product A", "Demo Category", "01/01/2018 09:00", 1, 9, "Demo", "", ""],
            ["Demo Product A", "Demo Category", "01/01/2018 10:00", 1, 10, "Demo", "", ""],
            ["Unmatched Demo Product", "Demo Category", "01/02/2018 09:00", 1, 9, "Demo", "", ""],
        ])
    return orders, logs


def run_sql(db, script, database):
    text = (ROOT / "sql" / script).read_text(encoding="utf-8")
    text = text.replace("DataCo_Analytics", database)
    with closing(db.cursor()) as cursor:
        for batch in re.split(r"^\s*GO\s*$", text, flags=re.MULTILINE | re.IGNORECASE):
            if not batch.strip():
                continue
            cursor.execute(batch)
            while cursor.nextset():
                pass


def run_pipeline(db, database, template, directory):
    orders, logs = write_fixtures(directory)
    shutil.copytree(ROOT / "python", directory / "python", ignore=shutil.ignore_patterns("__pycache__"))
    (directory / "docs").mkdir()
    env = {**os.environ, "DATACO_ODBC_CONNECTION": template.replace(PLACEHOLDER, database)}
    run_sql(db, "01_database_setup.sql", database)
    for dataset, path in (("orders", orders), ("logs", logs)):
        subprocess.run(
            [sys.executable, "python/import_raw_sql_server.py", "--dataset", dataset, "--csv", str(path)],
            cwd=directory, env=env, check=True,
        )
    for script in ("02_data_cleaning.sql", "03_dimensional_model.sql", "08_clickstream.sql"):
        run_sql(db, script, database)
    subprocess.run([sys.executable, "python/after_sql.py"], cwd=directory, env=env, check=True)
    run_sql(db, "07_data_validation.sql", database)

    from verify import verify_fixture
    reference = verify_fixture()["kpis"]
    kpis = json.loads((directory / "docs/kpi_results.json").read_text(encoding="utf-8"))
    keys = ("net_sales", "profit", "orders", "customers", "late_orders", "logistics_orders",
            "late_sales_exposure", "repeat_customers", "repeat_order_sales", "loss_making_lines")
    expected = {key: reference[key] for key in keys}
    actual = {key: kpis[key] for key in keys}
    if actual != expected:
        raise AssertionError(f"SQL/Python KPI mismatch: expected {expected}, observed {actual}")
    clickstream = json.loads((directory / "docs/clickstream_validation.json").read_text(encoding="utf-8"))
    if (clickstream["page_events"], clickstream["logged_products"], clickstream["matched_catalog_names"]) != (3, 2, 1):
        raise AssertionError(f"Synthetic clickstream mismatch: {clickstream}")
    with closing(db.cursor()) as cursor:
        stored = cursor.execute(
            "SELECT COUNT(*), SUM(CASE WHEN frequency > 1 THEN 1 ELSE 0 END) FROM analytics.customer_rfm"
        ).fetchone()
    if tuple(stored) != (reference["customers"], reference["repeat_customers"]):
        raise AssertionError(f"SQL RFM writeback mismatch: {tuple(stored)}")


def main():
    template = os.getenv("DATACO_DEMO_ODBC_CONNECTION", "")
    if template.count(PLACEHOLDER) != 1:
        raise SystemExit(f"Set DATACO_DEMO_ODBC_CONNECTION with Database={PLACEHOLDER} on a disposable instance.")
    import pyodbc

    database = f"DataCo_Demo_{uuid4().hex}"
    with TemporaryDirectory(prefix="dataco-sql-") as temp:
        with closing(pyodbc.connect(template.replace(PLACEHOLDER, "master"), autocommit=True)) as db:
            if db.execute("SELECT DB_NAME()").fetchval() != "master":
                raise RuntimeError("The demo connection must support selecting the database by name.")
            try:
                run_pipeline(db, database, template, Path(temp))
            finally:
                db.execute("USE master")
                db.execute(f"IF DB_ID(N'{database}') IS NOT NULL DROP DATABASE [{database}]")
    print("PASS: synthetic SQL import, fact rollup, clickstream and Python RFM writeback")


if __name__ == "__main__":
    main()
