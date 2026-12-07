# SQL Server and Power BI evidence checklist

Use the [runbook](SQL_TO_PYTHON_TO_POWERBI.md) on a local, access-controlled SQL Server instance. Record the date, Git commit, dataset version and file hashes, SQL Server version, ODBC driver, and Python versions. For Power BI, also record the Desktop version, dataset or synthetic fixture used, and slicer selections for each comparison.

## DataCo SQL Server run

See the [completed 7 December SQL Server run](sql_validation_2026-12-07.md) for an example. Record aggregate result sets from `sql/07_data_validation.sql` and the aggregate output of `python/after_sql.py`. Compare against the Python baseline at the audited commit, since the run writes new local outputs.

| Check | Published DataCo baseline |
| --- | ---: |
| Raw, clean, and fact item rows | 180,519 each |
| Order fact rows | 65,752 |
| Unmatched item rows | 0 |
| Finished item and order net sales | 14,476,738.58 each, within 0.02 |
| Finished customers and RFM writeback | 14,543 each |
| Eligible and late orders | 28,965 eligible, 16,633 late |
| Recorded net sales on late orders | 8,255,939.77 |
| Invalid delivery flags on eligible orders | 0 |
| Staged, cleaned, and aggregated page events | 469,977 each |

Mark each check as pass, fail, or skipped. Explain each difference in eligibility, source files, or rounding. Label synthetic execution evidence separately and use the synthetic expectations in the [demo guide](../demo/README.md) for that run.

## Power BI Desktop

| Check | Evidence to capture |
| --- | --- |
| Model | Screenshot showing dimensions, both fact tables, RFM, and relationship direction and cardinality |
| Default cards | Aggregate card screenshot and a table with the SQL and DAX value, difference, and pass or fail for each KPI |
| Date and market slicers | Capture the selection and compare order KPIs against SQL results for the same selection. Show RFM measures at their fixed snapshot. |
| Shipping-mode slicer | Check eligible orders, late orders, late rate, and associated sales for one mode against SQL. The December run had 6,872 late out of 17,285 eligible Standard Class orders (39.76%). |
| Clickstream | Show its independent date window and aggregate page events if included |

Capture report pages with aggregate visuals only. Remove row previews, identifiers, connection strings, machine and workspace names, and credentials from exported evidence. Keep the workbook local until embedded data and connection settings have been reviewed. Link completed evidence from [the validation record](validation_report.md).
