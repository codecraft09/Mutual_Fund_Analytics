# Mutual Fund Analytics – Data Dictionary

## 1. nav_history

| Column    | Data Type | Description                    |
| --------- | --------- | ------------------------------ |
| amfi_code | Integer   | Unique mutual fund scheme code |
| date      | Date      | NAV date                       |
| nav       | Float     | Net Asset Value of the fund    |

Source: NAV history CSV / MFAPI.

## 2. investor_transactions

| Column             | Data Type | Description                |
| ------------------ | --------- | -------------------------- |
| investor_id        | Text      | Unique investor identifier |
| transaction_date   | Date      | Transaction date           |
| amfi_code          | Integer   | Mutual fund scheme code    |
| transaction_type   | Text      | SIP, Lumpsum or Redemption |
| amount_inr         | Float     | Transaction amount in INR  |
| state              | Text      | Investor's state           |
| city               | Text      | Investor's city            |
| city_tier          | Text      | City classification        |
| age_group          | Text      | Investor age group         |
| gender             | Text      | Investor gender            |
| annual_income_lakh | Float     | Annual income in lakhs     |
| payment_mode       | Text      | Payment method             |
| kyc_status         | Text      | KYC verification status    |

Source: Investor transactions CSV.

## 3. scheme_performance

| Column            | Data Type | Description                      |
| ----------------- | --------- | -------------------------------- |
| amfi_code         | Integer   | Unique scheme code               |
| scheme_name       | Text      | Mutual fund name                 |
| fund_house        | Text      | Asset management company         |
| category          | Text      | Fund category                    |
| plan              | Text      | Direct or Regular plan           |
| return_1yr_pct    | Float     | One-year return percentage       |
| return_3yr_pct    | Float     | Three-year return percentage     |
| return_5yr_pct    | Float     | Five-year return percentage      |
| benchmark_3yr_pct | Float     | Three-year benchmark return      |
| alpha             | Float     | Excess return measure            |
| beta              | Float     | Market sensitivity measure       |
| sharpe_ratio      | Float     | Risk-adjusted return measure     |
| sortino_ratio     | Float     | Downside risk-adjusted return    |
| std_dev_ann_pct   | Float     | Annualized standard deviation    |
| max_drawdown_pct  | Float     | Maximum observed drawdown        |
| aum_crore         | Float     | Assets under management in crore |
| expense_ratio_pct | Float     | Annual expense ratio percentage  |

Source: Scheme performance CSV.
