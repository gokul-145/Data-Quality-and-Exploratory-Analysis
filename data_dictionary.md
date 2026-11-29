| Column | Type | Meaning |
|---|---|---|
| CustomerID | text | Unique synthetic ID (identifier, not a measure) |
| Gender | category | Female / Male |
| Age | integer | Customer age in years |
| TenureMonths | integer | Completed months since signup |
| SubscriptionType | category | Basic / Pro / Enterprise |
| MonthlyCharges | decimal | Monthly fee (currency not stated in file) |
| TotalCharges | decimal | Lifetime billed amount; equals Tenure x MonthlyCharges |
| ContractType | category | Month-to-Month / One Year / Two Year |
| SupportTickets | integer | Support tickets raised |
| PaymentMethod | category | Credit Card / Debit Card / Bank Transfer / UPI |
| Churn | category | Yes/No, whether customer left |
| Churned | 0/1 | Added: numeric churn flag |
| TenureBand | category | Added: 0-6, 7-12, 13-24, 25+ months |
