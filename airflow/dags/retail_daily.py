"""One run per day of retail_db: land the day's files -> refresh bronze -> dbt build."""
import os
from datetime import datetime, timedelta

from airflow.sdk import DAG, task
from airflow.providers.standard.operators.bash import BashOperator

DBT_DIR = "/opt/airflow/dbt/retail"
PROFILES_DIR = "/opt/airflow/include"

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

    @task(execution_timeout=timedelta(minutes=30))
    def refresh_bronze():
        """Start the bronze pipeline and wait. Raises if the update fails."""
        from databricks.sdk import WorkspaceClient
        from databricks.sdk.service.pipelines import UpdateInfoState

        w = WorkspaceClient()  # reads DATABRICKS_HOST and DATABRICKS_TOKEN
        pipeline_id = os.environ["BRONZE_PIPELINE_ID"]

        update_id = w.pipelines.start_update(pipeline_id=pipeline_id).update_id
        w.pipelines.wait_get_pipeline_idle(pipeline_id)

        state = w.pipelines.get_update(pipeline_id, update_id).update.state
        if state != UpdateInfoState.COMPLETED:
            raise RuntimeError(f"Bronze update {update_id} finished as {state}")
    
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=(
            f"cd {DBT_DIR} && "
            f"$DBT_BIN build --profiles-dir {PROFILES_DIR} --project-dir {DBT_DIR}"
        ),
        )

    generate_day >> refresh_bronze() >> dbt_build