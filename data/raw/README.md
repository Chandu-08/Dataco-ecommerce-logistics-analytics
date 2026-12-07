# Source input manifest

Download the three files from [DataCo Smart Supply Chain, Mendeley Data v5](https://data.mendeley.com/datasets/8gx2fvg2k6/5) and place them in this directory with their original filenames. The [publisher's v5 file metadata](https://data.mendeley.com/public-api/datasets/8gx2fvg2k6/files?folder_id=root&version=5) supplies the expected SHA-256 values below.

| File | Encoding | Purpose | SHA-256 |
| --- | --- | --- | --- |
| `DataCoSupplyChainDataset.csv` | Latin-1 | Orders and line items | `fa6d022ed437155e1a2f0378710602848703c8a7f203f7ff5d77805bf8480aa6` |
| `DescriptionDataCoSupplyChain.csv` | ASCII-compatible | Field reference for reading alongside the analysis | `9828e34669bd6d77e3b4463364cc44a5d52446b5e246fc258758cfe592566c4b` |
| `tokenized_access_logs.csv` | UTF-8 | Product page events | `7a4372df63a1e87f5add68bc036bb6064db09069998f25a679aec39f1a8d7765` |

On Windows, run `Get-FileHash -Algorithm SHA256 data/raw/*.csv` from the repository root. On Linux, run `sha256sum data/raw/*.csv`. Compare with the table before importing. For order-only exploration, run `python python/build.py --source data/raw/DataCoSupplyChainDataset.csv` in a disposable checkout after installing the public demo dependencies. That command regenerates the order KPI and validation files and detailed local exports. The full SQL Server readback requires the clickstream import.

The original order CSV contains customer fields, including a password-like column. The logs contain IP-like fields. Keep downloaded files, row-level extracts, and staging backups private. The committed CSVs in `data/processed/` contain aggregate outputs.
