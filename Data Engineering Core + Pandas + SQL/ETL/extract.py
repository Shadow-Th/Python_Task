import pandas as pd
from sqlalchemy import create_engine, text
import urllib

params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=KNIGHT\SQLEXPRESS;'
    r'DATABASE=BankSchema;'
    r'Trusted_Connection=yes;'
)
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}") 
def run_bank_data_load():
    try:
        df = pd.read_csv('sales_0.csv') 
        df['LoadDate'] = pd.Timestamp.now()
        df['OrderCategory'] = df['amount'].apply(lambda x: 'Premium' if x > 5000 else 'Standard')
        initial_count = len(df)
        df = df[(df['Order_id'] != 0) & (df['amount'].notnull()) & (df['amount'] > 0)]
        rows_cleaned = initial_count - len(df)
        df.to_sql('SalesData', con=engine, if_exists='replace', index=False)
        print(f"Successfully loaded {len(df)} rows into SQL Server!")
        print(f"Cleaned/Removed {rows_cleaned} invalid rows.")
        with engine.connect() as conn:
            res_count = conn.execute(text("SELECT COUNT(*) FROM SalesData")).scalar()
            print(f"Total rows in Table: {res_count}")
            res_cat = conn.execute(text("SELECT OrderCategory, COUNT(*) FROM SalesData GROUP BY OrderCategory")).fetchall()
            for row in res_cat:
                print(f"Category {row[0]}: {row[1]} records")

    except Exception as e:
        print(f"Error during Load: {e}")

if __name__ == "__main__":
    run_bank_data_load()