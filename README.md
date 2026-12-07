# DataCo E-Commerce Revenue, Customer Segmentation & Logistics

Where did late deliveries concentrate, how much recorded sales were on those orders, and which customer segments warrant follow-up? This case study reconciles item-level sales to individual orders, measures delivery performance by shipping mode, and segments customers using recency, frequency, and monetary value (RFM).

[Download the offline report](https://raw.githubusercontent.com/Chandu-08/Dataco-ecommerce-logistics-analytics/main/dashboards/four_page_report.html) · [Run the demo](#run-the-public-demo) · [Full runbook](docs/SQL_TO_PYTHON_TO_POWERBI.md)

**Execution status.** The real-data SQL Server → Python run reproduced the published KPIs, wrote back 14,543 RFM records, and regenerated the offline report. The synthetic demo also runs without a database. Power BI has a build guide and DAX measures, with Desktop validation pending. [SQL Server run evidence](docs/sql_validation_2026-12-07.md)

[![Late order rate by shipping mode, with eligible order counts](dashboards/shipping_mode.png)](dashboards/shipping_mode.png)

Save the HTML file and open it in a browser to use its Executive, Customers, Logistics, and Decisions tabs. Its charts are embedded.

## What the data shows

- **16,633 of 28,965 shipping-eligible orders were late (57.42%).** Late means actual shipping days exceeded scheduled days. These orders accounted for **8,255,939.77 in recorded net sales**. The source currency and any revenue loss from lateness are unknown.
- **4,497 of 4,497 eligible First Class orders classified as late.** Audit scheduled-day definitions and shipment timestamps before changing shipping policies.
- **7,488 of 14,543 finished-order customers (51.49%) made repeat purchases.** Use the RFM segments to define a retention experiment and measure subsequent purchases and profit after offer costs.

| Metric | Result | Definition |
| --- | ---: | --- |
| Raw item rows | 180,519 | Original order CSV rows |
| Distinct orders | 65,752 | Distinct order IDs across all statuses |
| Finished-order net sales | 14,476,738.58 | Item totals for COMPLETE and CLOSED orders |
| Finished-order recorded profit | 1,779,716.84 | Sum of recorded item-level profit for those orders |
| Product page events | 469,977 | Events during September 2017–January 2018 |
| Logged products matched to catalog | 72 of 76 | Exact product-name match after trimming and lowercasing |

COMPLETE and CLOSED are reporting statuses. Payment settlement and accounting profit are unverified. The access logs support product-level comparisons and lack the customer or order keys required for conversion attribution. [KPI definitions](docs/kpi_definitions.md) · [Published KPI values](docs/kpi_results.json) · [Business recommendations](docs/business_insights.md) · [Limitations](docs/limitations.md)

## Run the public demo

From a Git checkout with Python 3.11–3.13:

```bash
python -m pip install -r demo/requirements.txt
python demo/verify.py
python demo/audit_public.py
```

The invented six-row fixture yields **five orders, four finished orders, 290.00 finished net sales, and one late order out of three eligible orders**. Both checks should print `PASS`. [Demo scope and SQL smoke test](demo/README.md)

## Reproduce the full analysis

[Source files and SHA-256 checksums](data/raw/README.md) · [SQL Server → Python → Power BI runbook](docs/SQL_TO_PYTHON_TO_POWERBI.md) · [Power BI model and measures](powerbi/) · [Validation evidence checklist](docs/validation_evidence.md)

SQL Server stages orders and access logs, cleans the inputs, and builds item and order facts plus product-view aggregates. Python reads the SQL facts, builds RFM and retention cohorts, and writes customer segments back to SQL Server. The Power BI guide defines relationships, measures, and visuals for those analytics tables. SQL and Python both reconcile sales across item and order grain.

**Dataset credit.** Fabian Constante, Fernando Silva, and António Pereira, *DataCo Smart Supply Chain for Big Data Analysis*, Mendeley Data v5, CC BY 4.0, DOI [10.17632/8gx2fvg2k6.5](https://data.mendeley.com/datasets/8gx2fvg2k6/5). Store the original files and row-level extracts locally. The order data includes personal fields and the access logs include IP-like fields. Public assets use aggregates or invented data.
