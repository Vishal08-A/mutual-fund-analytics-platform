# Bluestock Mutual Fund Analytics
## Database Data Dictionary

### Database Information
- Database: `bluestock_mf.db`
- Database engine: SQLite
- Total tables: 6
- Total records: 80,245

---

### 1. dim_fund — Fund Dimension

Stores mutual fund scheme information.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique scheme identifier (PK) |
| fund_house | TEXT | Mutual fund company |
| scheme_name | TEXT | Scheme name |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund subcategory |
| plan | TEXT | Direct or Regular |
| launch_date | DATE | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Expense ratio |
| exit_load_pct | REAL | Exit load |
| min_sip_amount | REAL | Minimum SIP amount |
| min_lumpsum_amount | REAL | Minimum lumpsum |
| fund_manager | TEXT | Fund manager |
| risk_category | TEXT | Risk classification |
| sebi_category_code | TEXT | SEBI category code |

### 2. dim_date — Date Dimension

Stores calendar information.

| Column | Data Type | Description |
|---|---|---|
| date | TEXT | Calendar date (PK) |
| year | INTEGER | Calendar year |
| month | INTEGER | Calendar month |
| day | INTEGER | Day of month |
| quarter | INTEGER | Calendar quarter |

### 3. fact_nav — NAV Fact Table

Stores historical NAV values.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Scheme identifier (FK) |
| date | TEXT | NAV date (FK) |
| nav | REAL | Net Asset Value |

Primary key: (amfi_code, date)

### 4. fact_transactions — Transaction Fact Table

Stores investor transaction information.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Transaction identifier (PK) |
| investor_id | TEXT | Investor identifier |
| transaction_date | TEXT | Transaction date (FK) |
| amfi_code | INTEGER | Scheme identifier (FK) |
| transaction_type | TEXT | Transaction type |
| amount_inr | REAL | Transaction amount |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| city_tier | TEXT | City classification |
| age_group | TEXT | Investor age group |
| gender | TEXT | Investor gender |
| annual_income_lakh | REAL | Annual income |
| payment_mode | TEXT | Payment method |
| kyc_status | TEXT | KYC status |

### 5. fact_performance — Performance Fact Table

Stores scheme-level performance metrics.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Scheme identifier (PK, FK) |
| return_1yr_pct | REAL | One-year return |
| return_3yr_pct | REAL | Three-year return |
| return_5yr_pct | REAL | Five-year return |
| benchmark_3yr_pct | REAL | Three-year benchmark return |
| alpha | REAL | Alpha metric |
| beta | REAL | Beta metric |
| sharpe_ratio | REAL | Sharpe ratio |
| sortino_ratio | REAL | Sortino ratio |
| std_dev_ann_pct | REAL | Annualized standard deviation |
| max_drawdown_pct | REAL | Maximum drawdown |
| aum_crore | REAL | Scheme AUM |
| expense_ratio_pct | REAL | Expense ratio |
| morningstar_rating | INTEGER | Morningstar rating |
| risk_grade | TEXT | Risk grade |

### 6. fact_aum — AUM Fact Table

Stores fund-house-level AUM information.

| Column | Data Type | Description |
|---|---|---|
| date | TEXT | Reporting date (FK) |
| fund_house | TEXT | Fund house |
| aum_lakh_crore | REAL | AUM in lakh crore |
| aum_crore | REAL | AUM in crore |
| num_schemes | INTEGER | Number of schemes |

Primary key: (date, fund_house)

---

## Database Relationships

- dim_fund → fact_nav
- dim_date → fact_nav
- dim_fund → fact_transactions
- dim_date → fact_transactions
- dim_fund → fact_performance
- dim_date → fact_aum

## Database Summary

| Table | Records |
|---|---:|
| dim_fund | 40 |
| dim_date | 1,297 |
| fact_nav | 46,000 |
| fact_transactions | 32,778 |
| fact_performance | 40 |
| fact_aum | 90 |
| **Total** | **80,245** |

Database integrity was checked using SQLite foreign-key validation.