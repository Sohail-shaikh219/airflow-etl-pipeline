from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import os

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, '../data/sales.csv')
OUTPUT_PATH = os.path.join(BASE_DIR, '../data/sales_summary.csv')

# Define Python functions
def extract():
    df = pd.read_csv(DATA_PATH)
    print("Extracted Data:")
    print(df.head())

def transform():
    df = pd.read_csv(DATA_PATH)
    summary = df.groupby('category')['sales'].sum().reset_index()
    summary.to_csv(OUTPUT_PATH, index=False)
    print("Transformed Data:")
    print(summary)

def load():
    df = pd.read_csv(OUTPUT_PATH)
    print("Loaded Data:")
    print(df)

# DAG default arguments
default_args = {
    'owner': 'Sohail Shaikh',
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
}

# Define DAG
with DAG(
    'etl_sales_pipeline',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    description='ETL pipeline example by Sohail Shaikh',
) as dag:

    extract_task = PythonOperator(
        task_id='extract_data',
        python_callable=extract
    )

    transform_task = PythonOperator(
        task_id='transform_data',
        python_callable=transform
    )

    load_task = PythonOperator(
        task_id='load_data',
        python_callable=load
    )

    extract_task >> transform_task >> load_task
