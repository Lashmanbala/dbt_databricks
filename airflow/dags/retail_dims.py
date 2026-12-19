"""Run once, by hand: copies the reference tables (departments, categories, products, customers)."""
from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="retail_dims",
    schedule=None,
    start_date=datetime(2013, 7, 25),
    catchup=False,
    tags=["retail"],
) as dag:
    BashOperator(
        task_id="land_dimensions",
        bash_command="python /opt/airflow/data_generator/generator.py dims",
    )