import pandas as pd
from psycopg2 import OperationalError
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import urllib, logging, time
file_path = 'customer_data1.csv'
logging.basicConfig(filename='etl_errors.log', level=logging.ERROR)
def extract_csv(file_path):
    df = pd.read_csv(file_path)
    return df

def load_with_retry(df, engine, table_name, max_retries=3):
    attempt = 0
    while attempt < max_retries:
        try:
            df.to_sql(table_name, engine, if_exists='append', index=False)
            print(f"Successfully loaded to {engine.name}")
            return True
        except OperationalError as e:
            attempt += 1
            wait_time = attempt * 5 
            logging.error(f"Attempt {attempt} failed for {engine.name}: {e}")
            print(f"Retrying in {wait_time}s")
            time.sleep(wait_time)
            
    print(f"Failed to load to {engine.name}")
    return False

def transform_data(df):
    df.columns = [c.lower().strip() for c in df.columns]
    if 'status' in df.columns:
        df['status'] = df['status'].fillna('Unknown')
    return df

def run_pipeline(file_path, table_name):
    #pg_engine = create_engine('postgresql://user:thasneem@localhost:5432/sam_db')
    params = urllib.parse.quote_plus(
        r'DRIVER={ODBC Driver 17 for SQL Server};'
        r'SERVER=KNIGHT\SQLEXPRESS;'
        r'DATABASE=BanksSchema;'
        r'Trusted_Connection=yes;'
    )
    ms_engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
    raw_data = extract_csv(file_path)
    cleaned_data = transform_data(raw_data)
    #load_with_retry(cleaned_data, pg_engine, table_name)
    load_with_retry(cleaned_data, ms_engine, table_name)

if __name__ == "__main__":
    run_pipeline('customer_data1.csv', 'target_table')



    

    

