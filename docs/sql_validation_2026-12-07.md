# DataCo SQL Server validation · 7 December 2026

The three local CSVs matched the [Mendeley v5 SHA-256 manifest](../data/raw/README.md). The run used the analysis code from commit `e9e457badf322cc1b23c5720b04ee668afe40187` and this branch's revision of `sql/07_data_validation.sql` (Git blob `5a8ee93f6178c4b7eeff20af447987daf1aaed35`). The revision reports a zero count when there are no unmatched item rows.

**Environment.** SQL Server 2022 Developer on Linux, build `16.0.4315.2`, Microsoft ODBC Driver `18.5.1.1`, Python `3.12.16`, pyodbc `5.5.0`, pandas `2.2.3`, NumPy `2.3.5`, and Matplotlib `3.10.8`.

**Executed.** Set up SQL Server, imported the order and access-log inputs, built the SQL facts and clickstream aggregates, read them from Python, wrote RFM segments back to SQL Server, ran SQL analysis and validation, and generated the offline HTML report from the new aggregates. Setup and analysis ran against a disposable local SQL Server database.

| Aggregate check | Expected | Observed |
| --- | ---: | ---: |
| Raw, clean, and fact item rows | 180,519 each | 180,519 each |
| Order fact rows | 65,752 | 65,752 |
| Unmatched item rows | 0 | 0 |
| Finished item-level net sales | 14,476,738.58 | 14,476,738.58 |
| Finished order-level net sales | 14,476,738.58 | 14,476,738.58 |
| Finished orders | 28,965 | 28,965 |
| Finished-order customers and RFM writeback | 14,543 each | 14,543 each |
| Eligible delivery orders | 28,965 | 28,965 |
| Late delivery orders | 16,633 | 16,633 |
| Late delivery rate | 57.42% | 57.42% |
| Recorded net sales on late orders | 8,255,939.77 | 8,255,939.77 |
| Invalid delivery flags on eligible orders | 0 | 0 |
| Staged, cleaned, and aggregated page events | 469,977 each | 469,977 each |

The net sales totals reconciled within 0.02 before rounding. All values in the [published order KPI JSON](kpi_results.json) matched the SQL-derived Python results. The [clickstream counts and date window](clickstream_validation.json) also matched. pandas issued its standard DB-API compatibility warning for the direct pyodbc connection. All queries and writeback completed on the versions listed above.

Use this SQL run as the baseline for the [Power BI Desktop reconciliation](validation_evidence.md#power-bi-desktop). Power BI Desktop execution and screenshots are pending.
