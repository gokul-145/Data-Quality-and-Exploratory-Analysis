# Task 2: Data Quality and Exploratory Analysis (Customer Churn)

**Files:** `analysis.py` (code), `data/customer_churn_raw.csv` (original), `outputs/customer_churn_clean.csv`, `outputs/cleaning_log.txt`, `data_dictionary.md`. Run: `pip install pandas` then `python analysis.py`.

## 1. Data profile
- 15 rows, 11 columns. Types: 4 numeric measures (Age, TenureMonths, MonthlyCharges, SupportTickets) plus TotalCharges; 5 categorical fields; CustomerID is an identifier only (never aggregated).
- Missing values: **0**. Duplicate rows: **0**. Duplicate IDs: **0**.
- Impossible values (negative tenure/tickets, age outside 18-100, charges <= 0): **0**.
- Consistency check: TotalCharges = TenureMonths x MonthlyCharges for **all 15 rows**.
- Outliers (1.5 x IQR rule) in Age, Tenure, MonthlyCharges, SupportTickets: **0**.

## 2. Cleaning decisions (no rows deleted)
| Step | Decision |
|---|---|
| Whitespace/case | Trimmed text fields; no label variants found |
| Churn flag | Added `Churned` (Yes=1, No=0) for calculations |
| Tenure band | Added `TenureBand` (0-6, 7-12, 13-24, 25+ months) |
| Missing/duplicates/outliers | None found, so nothing removed or imputed |
| Assumption | Currency units are not stated in this file (the guide says INR); values were left as supplied |

Note: the supplied guide lists fields like `contract_type` (monthly/quarterly/annual); the CSV uses `ContractType` (Month-to-Month/One Year/Two Year) and has extra columns. I followed the actual CSV.

## 3. Summary statistics
- Churn rate: **7 of 15 (46.7%)**.
- Mean tenure 18.8 months (median 15); mean monthly charge 84.66; mean tickets 2.5 (median 2); mean age 39.1.

| Segment | Customers | Churned | Churn rate |
|---|---|---|---|
| Month-to-Month | 7 | 7 | 100% |
| One Year | 4 | 0 | 0% |
| Two Year | 4 | 0 | 0% |
| Basic | 7 | 5 | 71% |
| Pro | 4 | 2 | 50% |
| Enterprise | 4 | 0 | 0% |
| UPI | 4 | 3 | 75% |
| Debit Card | 2 | 2 | 100% |
| Credit Card | 6 | 2 | 33% |
| Bank Transfer | 3 | 0 | 0% |
| Tenure 0-12 months | 6 | 6 | 100% |
| Tenure 25+ months | 4 | 0 | 0% |

Churned vs retained (medians): tickets 4 vs 1; monthly charge 49.99 vs 114.99. Mean tenure 7.0 vs 29.1 months.
Churned customers all had 3-6 tickets and tenure of 2-14 months. Retained customers had at most 2 tickets.

## 4. Recommendation
- **Audience:** Month-to-Month customers in their first 12 months with 3+ support tickets (mostly Basic plan, UPI/debit payers).
- **Decision:** Contact these customers first with a retention or contract-upgrade offer.
- **Supporting metric:** all 7 Month-to-Month customers churned (100%) vs 0 of 8 on annual contracts; churned customers averaged 4+ tickets.
- **Uncertainty:** only 15 synthetic records, so rates are very unstable. Contract type, tenure, and tickets overlap heavily, so their separate effects can't be isolated. These are descriptive findings, not predictions, and not proof of cause.
- **Next measurement:** run a pilot on a larger sample, comparing churn in contacted vs not-contacted Month-to-Month customers over the next 90 days.
