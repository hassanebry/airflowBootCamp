from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from datetime import datetime

with dag (
    dag_id="hello_airflow",
    start_date=datetime(2026, 8, 27),
    schedule=None,
    catchup=False,
    tags=["exo1"],
):
    tache1 = BashOperator(
        task_id="tache1",
        bash_command="echo 'Bonjour depuis Airflow'",
    )