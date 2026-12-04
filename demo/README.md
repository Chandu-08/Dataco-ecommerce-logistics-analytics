# Public demonstration and evidence

`synthetic_orders.csv` is **invented**, contains six item rows and no names, email, addresses, passwords, IPs or URLs. Its small integer order/customer keys are fictional fixture keys, not pseudonyms from the original data. It uses only the 27 fields needed by `python/build.py`; the private original has 53 fields. Never blend its counts with real DataCo results.

From the repository root, install the Python dependencies (`python -m pip install -r requirements.txt`) and run:

```bash
python demo/verify.py
python demo/audit_public.py
```

`verify.py` calls the actual `clean`, `segment` and `summary` functions from `python/build.py` without writing any results into `docs/` or `data/processed/`. It checks six rows roll up to five orders, five finished item rows become four finished orders, 290.00 in finished net sales reconciles to the order grain, and one of three shipping-eligible orders is late with 150.00 in associated sales. It also tests excluded pending orders, canceled shipping, a repeat customer, a discount, and a loss-making item. The workflow in `.github/workflows/demo.yml` reruns these checks on pull requests and relevant pushes. `audit_public.py` checks tracked aggregate CSV headers and prevents committing named raw or row-level exports; it is a guard, not a comprehensive privacy review of every format.

**Evidence boundaries:** This public fixture proves the Python transformations and KPI definitions work for these cases. The observed 180,519 source rows, 28,965 finished orders and other real dataset figures in `docs/kpi_results.json` came from the private source validation described in `docs/validation_report.md`. No SQL Server execution, SQL-to-Python round trip, or Power BI report is claimed by this demo. The charts and offline HTML report in `dashboards/` are presentation artifacts for those previously validated aggregates; no `.pbix` is published.

## To complete a production-path validation on a connected machine

1. Keep the raw CSVs and SQL staging local and access-controlled. Run the sequence in `docs/SQL_TO_PYTHON_TO_POWERBI.md` on SQL Server. Save a **redacted text transcript** of `sql/07_data_validation.sql` with source/clean/item counts, item/order net sales, eligible/late counts, customer/RFM counts, invalid flag count and access-event reconciliation. No row samples or connection string.
2. Compare the resulting counts and KPIs to `docs/validation_results.json` and `docs/kpi_results.json`. Record execution date, SQL Server version, script commit SHA, each match or deviation, and explanations. A recorded SQL run is the missing evidence; do not mark this step complete from the synthetic CI check.
3. In Power BI Desktop, capture an image of the **model relationships and non-sensitive aggregate cards**, and a short measure reconciliation table against SQL results. Check slicer denominators and the separate clickstream observation window. Remove workspace names, credentials, personal fields and source row previews before publishing.
4. Add a dated section to `docs/validation_report.md` linking the redacted transcript and reconciliation. Update the README only after these checks actually run; a `.pbix` can be shared only after reviewing embedded data and connection settings.
