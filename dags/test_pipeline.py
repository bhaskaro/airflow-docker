from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

def show_message():
    print("🚀 Airflow is running inside Docker successfully!")

default_args = {
    "owner": "voggu",
    "retries": 2,
    "retry_delay": timedelta(seconds=10),
}

with DAG(
    dag_id="docker_airflow_test",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["test"],
) as dag:

    task1 = BashOperator(
        task_id="print_date",
        bash_command="date"
    )

    task2 = PythonOperator(
        task_id="python_test",
        python_callable=show_message
    )

    task3 = BashOperator(
        task_id="system_info",
        bash_command="uname -a"
    )

    task1 >> task2 >> task3

