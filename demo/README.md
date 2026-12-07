# Public demonstration and evidence

`synthetic_orders.csv` is **invented**, contains six item rows and no names, email, addresses, passwords, IPs or URLs. Its small integer order/customer keys are fictional fixture keys, not pseudonyms from the original data. It uses only the 27 fields needed by `python/build.py`; the private original has 53 fields. Never blend its counts with real DataCo results.

From the repository root, use Python 3.11–3.13 and install the two pinned demo dependencies (`python -m pip install -r demo/requirements.txt`) and run:

```bash
python demo/verify.py
python demo/audit_public.py
```

`verify.py` calls the actual `clean`, `segment` and `summary` functions from `python/build.py` without writing any results into `docs/` or `data/processed/`. It checks six rows roll up to five orders, five finished item rows become four finished orders, 290.00 in finished net sales reconciles to the order grain, and one of three shipping-eligible orders is late with 150.00 in associated sales. It also tests excluded pending orders, canceled shipping, a repeat customer, a discount, and a loss-making item. The workflow in `.github/workflows/demo.yml` reruns these checks on pull requests and relevant pushes. `audit_public.py` checks tracked aggregate CSV headers and prevents committing named raw or row-level exports; it is a guard, not a comprehensive privacy review of every format.

The observed 180,519 source rows, 28,965 finished orders and other DataCo figures are tracked separately in [the validation record](../docs/validation_report.md). The four-page HTML report presents those DataCo aggregates.

## Run the synthetic SQL Server smoke test

On a dedicated local SQL Server test instance, install ODBC Driver 18 and run `python -m pip install -r requirements.txt -r demo/requirements.txt` in your virtual environment. Set `DATACO_DEMO_ODBC_CONNECTION` in the environment with the literal database placeholder. A Windows integrated-authentication example:

```powershell
$env:DATACO_DEMO_ODBC_CONNECTION = 'DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=__DATACO_DATABASE__;Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes'
python demo/verify_sql.py
```

The account needs permission to create and drop the temporary demo database. The test creates a database named `DataCo_Demo_` followed by a random suffix and drops it after the attempt. It expands the six invented order rows to the importer schema with blank unused fields, adds three invented page events, and runs the repository's normal importer, SQL scripts, and Python readback and writeback. It compares the resulting KPIs with the database-free demo, verifies three RFM rows with one repeat customer in SQL Server, and checks three page events across two product names with one catalog match. Generated files live in a temporary directory. The public GitHub workflow runs the database-free checks.

## DataCo and Power BI evidence

The [December SQL Server run](../docs/sql_validation_2026-12-07.md) validates the DataCo SQL-to-Python path. These steps describe how to repeat the run and add Power BI evidence.

1. Keep the raw CSVs and SQL staging local and access-controlled. Run the sequence in `docs/SQL_TO_PYTHON_TO_POWERBI.md` on SQL Server. Save a **redacted text transcript** of `sql/07_data_validation.sql` with source/clean/item counts, item/order net sales, eligible/late counts, customer/RFM counts, invalid flag count and access-event reconciliation. No row samples or connection string.
2. Compare the resulting counts and KPIs to `docs/validation_results.json` and `docs/kpi_results.json`. Record execution date, SQL Server version, script commit SHA, each match or deviation, and explanations. Use results from the DataCo inputs when recording DataCo validation.
3. In Power BI Desktop, capture an image of the **model relationships and non-sensitive aggregate cards**, and a short measure reconciliation table against SQL results. Check slicer denominators and the separate clickstream observation window. Remove workspace names, credentials, personal fields and source row previews before publishing.
4. Add a dated section to `docs/validation_report.md` linking the redacted transcript and reconciliation. Update the README only after these checks actually run; a `.pbix` can be shared only after reviewing embedded data and connection settings.
