import pandas as pd, numpy as np
df = pd.read_csv('data/customer_churn_raw.csv')
log = []
# 1. Profile
log.append(f"Rows={len(df)}, columns={df.shape[1]}")
log.append(f"Missing values: {int(df.isna().sum().sum())}")
log.append(f"Duplicate rows: {int(df.duplicated().sum())}; duplicate CustomerID: {int(df.CustomerID.duplicated().sum())}")
# 2. Clean / validate
for c in ['Gender','SubscriptionType','ContractType','PaymentMethod','Churn']:
    df[c] = df[c].str.strip()
df['Churned'] = (df.Churn == 'Yes').astype(int)
impossible = ((df.Age<18)|(df.Age>100)|(df.TenureMonths<0)|(df.MonthlyCharges<=0)|(df.SupportTickets<0)).sum()
log.append(f"Impossible values (age, tenure, charges, tickets): {int(impossible)}")
df['ExpectedTotal'] = (df.TenureMonths*df.MonthlyCharges).round(2)
mismatch = ((df.ExpectedTotal-df.TotalCharges).abs()>0.01).sum()
log.append(f"TotalCharges != Tenure x MonthlyCharges: {int(mismatch)}")
for c in ['Age','TenureMonths','MonthlyCharges','SupportTickets']:
    q1,q3 = df[c].quantile([.25,.75]); i=q3-q1
    n=((df[c]<q1-1.5*i)|(df[c]>q3+1.5*i)).sum()
    log.append(f"IQR outliers in {c}: {int(n)}")
df['TenureBand'] = pd.cut(df.TenureMonths,[0,6,12,24,100],labels=['0-6','7-12','13-24','25+'])
df.drop(columns='ExpectedTotal').to_csv('outputs/customer_churn_clean.csv',index=False)
open('outputs/cleaning_log.txt','w').write('\n'.join(log))
print('\n'.join(log))
print(df.describe().round(2).T)
for c in ['ContractType','SubscriptionType','PaymentMethod','TenureBand']:
    print(df.groupby(c,observed=True).Churned.agg(['count','sum','mean']))
