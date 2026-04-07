# PhonePe Pulse Analysis

This project analyzes the PhonePe Pulse dataset stored in:

- `data/raw/phonepe_pulse_raw_data_q12018_to_q22021.xlsx`

## Files

- `src/phonepe_analysis.py` — main analysis script
- `requirements.txt` — Python dependencies

## Dataset Coverage

The workbook contains these key sheets:

- `State_Txn and Users`
- `State_TxnSplit`
- `State_DeviceData`
- `District_Txn and Users`
- `District Demographics`

## Analysis Included

- dataset preview and descriptive statistics
- column data-type inspection
- missing value checks and percentages
- unique state and district counts
- transaction volume and amount by state
- top and bottom states by transaction volume
- most frequent transaction type by state and quarter
- top device brand by state
- district population ranking
- average transaction value by state
- app-open trend summaries
- district code mapping export
- state-level data quality comparison using district totals
- registered users to population ratio
- population vs transaction correlation
- average transaction amount per user

## Run

```bash
pip install -r requirements.txt
python src/phonepe_analysis.py
```

## Output

Generated files are written to:

- `outputs/`

The current script exports:

- `outputs/district_code_mapping.csv`

