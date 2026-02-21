from datetime import datetime
from airflow import DAG
from airflow.providers.ssh.operators.ssh import SSHOperator

with DAG(
    dag_id="remote_bash_dag",
    start_date=datetime(2026, 1, 1),
    schedule="* * * * *",   # every minute
    # schedule=None,
    catchup=False,
    tags=["test", "voggu"],
) as dag:

    task1 = SSHOperator(
        task_id="run_script1",
        ssh_conn_id="docker_master_ssh_conn",
        command="bash /scratch/voggu/airflow-docker/bash_scripts/script1.sh ",
    )

    task2 = SSHOperator(
        task_id="run_script2",
        ssh_conn_id="docker_master_ssh_conn",
        command="bash /scratch/voggu/airflow-docker/bash_scripts/script2.sh ",
    )
    
    task3 = SSHOperator(
        task_id="run_script3",
        ssh_conn_id="docker_master_ssh_conn",
        command="bash /scratch/voggu/airflow-docker/bash_scripts/script3.sh ",
    )
    
    task4 = SSHOperator(
        task_id="run_script4",
        ssh_conn_id="docker_master_ssh_conn",
        command="bash /scratch/voggu/airflow-docker/bash_scripts/script4.sh ",
    )
    
    task5 = SSHOperator(
        task_id="run_script5",
        ssh_conn_id="docker_master_ssh_conn",
        command="bash /scratch/voggu/airflow-docker/bash_scripts/script5.sh ",
    )

    task1 >> task2 >> task3 >> task4 >> task5

