"""One run per day of retail_db: land the day's files -> refresh bronze -> dbt build."""
from datetime import datetime, timedelta

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

default_args = {
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="retail_daily",
    schedule="@daily",
    start_date=datetime(2013, 7, 25),
    end_date=datetime(2014, 7, 24),
    catchup=True,
    max_active_runs=1,
    default_args=default_args,
    tags=["retail"],
) as dag:

    generate_day = BashOperator(
        task_id="generate_day",
        bash_command="python /opt/airflow/data_generator/generator.py {{ ds }}",
    )