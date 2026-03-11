from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy import create_engine

def extract_customer_data():
    df = pd.read_csv('customer_data1.csv')
    df.to_csv('staging_data.csv')
    return "staging_data.csv"

def transform_customer_data(ti):
    file_to_clean = ti.xcom_pull(task_ids='extract_step')
    df = pd.read_csv(file_to_clean)
    df.columns = [c.lower().strip() for c in df.columns]
    df.to_csv('clean_customers.csv', index=False)
    return 'clean_customers.csv'

def load_to_mssql(ti):
    file_load = ti.xcom_pull(task_ids = 'transform_step')
    df = pd.read_csv(file_load)
    connection = "mssql+pyodbc://KNIGHT\SQLEXPRESS/BanksSchema?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes"
    engine = create_engine(connection)
    df.to_sql('target_table', engine, if_exists='append', index=False)

default_args = {
    'owner': 'data_eng_admin',
    'retries': 3,                          
    'retry_delay': timedelta(minutes=5),}

with DAG(
    dag_id='customerdata_sync_v1',
    default_args=default_args,
    description='Syncs customer data from CSV to SQL Server daily',
    schedule='@daily',             
    start_date=datetime(2026, 2, 25),
    catchup=False,) as dag:

    start = EmptyOperator(task_id='start_pipeline')

    extract_task = PythonOperator(
        task_id='extract_step',
        python_callable=extract_customer_data)

    transform_task = PythonOperator(
        task_id='transform_step',
        python_callable=transform_customer_data)

    load_task = PythonOperator(
        task_id='load_step',
        python_callable=load_to_mssql)
    end = EmptyOperator(task_id='end_pipeline')

    start >> extract_task >> transform_task >> load_task >> end

