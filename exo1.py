from airflow import DAG
from airflow.operators.bash_operator import BashOperator

def hello_airflow(ti=None):
    print("Bonjour depuis Airflow")
    execute_my_script = BashOperator(
        task_id="hello_airflow",
        bash_command="echo Bonjour depuis Airflow",
    )

with dag (
    name="hello_airflow",
    default_args = {
        "owner": "airflow",
        "depends_on_past": False,
        "retries": 3
    },
    catchup=False,
    description="Hello Airflow",
    max_active_runs=1,
    ):
    task1 = BashOperator(
        task_id="hello_airflow",
        bash_command="echo Bonjour depuis Airflow",
    )

    task1