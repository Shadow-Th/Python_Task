import pandas as pd
import matplotlib.pyplot as plt
import json
import numpy as np
import urllib
from sqlalchemy import create_engine, text

params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=KNIGHT\SQLEXPRESS;'
    r'DATABASE=BankSchema;'
    r'Trusted_Connection=yes;'
)

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

df = pd.read_csv('annual-enterprise-survey-2024-financial-year-provisional.csv')
df['Value'] = pd.to_numeric(df['Value'].astype(str).str.replace(',', ''), errors='coerce')
df = df.dropna(subset=['Value'])

def get_var(code):
    return df[df['Variable_code'] == code][['Year', 'Industry_name_NZSIOC', 'Value']].rename(columns={'Value': code})

income = get_var('H01') 
expenditure = get_var('H08')  
wages = get_var('H09') 
profit = get_var('H12') 
assets = get_var('H19')  
equity = get_var('H25')  

kpi_df = income.merge(expenditure, on=['Year', 'Industry_name_NZSIOC']) \
               .merge(wages, on=['Year', 'Industry_name_NZSIOC']) \
               .merge(profit, on=['Year', 'Industry_name_NZSIOC']) \
               .merge(assets, on=['Year', 'Industry_name_NZSIOC']) \
               .merge(equity, on=['Year', 'Industry_name_NZSIOC'])

kpi_df['Profit_Margin_Pct'] = (kpi_df['H12'] / kpi_df['H01']) * 100
kpi_df['Labor_Cost_Ratio_Pct'] = (kpi_df['H09'] / kpi_df['H01']) * 100
kpi_df['Expense_Ratio_Pct'] = (kpi_df['H08'] / kpi_df['H01']) * 100
kpi_df['ROA_Pct'] = (kpi_df['H12'] / kpi_df['H19']) * 100
kpi_df['ROE_Pct'] = (kpi_df['H12'] / kpi_df['H25']) * 100
kpi_df = kpi_df.replace([np.inf, -np.inf], np.nan).dropna()
output_json = kpi_df.to_dict(orient='records')

with open('industry_kpis.json', 'w') as f:
    json.dump(output_json, f, indent=4)
top_10_2024 = kpi_df[kpi_df['Year'] == 2024].sort_values(by='Profit_Margin_Pct', ascending=False).head(10)


kpi_df.to_sql('IndustryKPIs', con=engine, if_exists='replace', index=False)
with engine.connect() as conn:
    query = text("SELECT COUNT(*) FROM IndustryKPIs")
    result = conn.execute(query).scalar()

plt.figure(figsize=(12, 8))
plt.barh(top_10_2024['Industry_name_NZSIOC'], top_10_2024['Profit_Margin_Pct'], color='skyblue')
plt.xlabel('Profit Margin (%)')
plt.ylabel('Industry')
plt.title('Top 10 Industries by Profit Margin (2024)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('top_industries_profit_margin.png')

print(kpi_df[['Year', 'Industry_name_NZSIOC', 'Profit_Margin_Pct', 'ROE_Pct']].head(10))  