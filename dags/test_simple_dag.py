from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


def print_hello():
    print("Hello from Airflow!")
    print("This is running inside a Celery worker.")


with DAG(
    dag_id="test_simple_dag",
    start_date=datetime(2026, 1, 1),
    # schedule_interval="@daily",
    schedule="* * * * *",   # every minute
    catchup=False,
    tags=["test"],
) as dag:

    task1 = PythonOperator(
        task_id="print_hello_task",
        python_callable=print_hello,
    )

    task2 = BashOperator(
        task_id="print_date_task",
        bash_command="date",
    )

    task1 >> task2

