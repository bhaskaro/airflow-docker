# 🚀 Apache Airflow (Docker Compose – CeleryExecutor Setup)

This repository provides a production-style Apache Airflow setup using **Docker Compose** with:

* **CeleryExecutor**
* **Postgres** (metadata database)
* **Redis** (Celery broker)
* Webserver, Scheduler, and Worker running as separate containers

It includes multiple DAG examples demonstrating:

* Sequential task execution
* BashOperator usage
* PythonOperator usage
* Remote execution using SSHOperator
* Scheduling (manual + cron-based)
* Conditional execution via exit codes

---

# 🏗 Architecture Overview

This setup uses a distributed execution model.

```
Airflow Webserver  →  UI
Airflow Scheduler  →  Determines what to run
Redis              →  Task queue (Celery broker)
Airflow Worker     →  Executes tasks
Postgres           →  Stores metadata (DAG runs, task states, connections)
```

Execution flow:

```
DAG defined → Scheduler parses → Task queued in Redis → Worker executes → State saved in Postgres → UI displays result
```

---

# 📦 What This Repository Provides

* Celery-based distributed Airflow execution
* Persistent Postgres metadata via Docker volume
* Redis broker for task distribution
* Sample DAGs for testing execution flow
* SSH-based remote execution example
* Logs mounted locally for inspection

---

# 📋 Prerequisites

* Docker Engine (20.10+ recommended)
* Docker Compose plugin
* At least 4GB RAM recommended

---

# ⚡ Quick Start

## 1️⃣ Initialize Airflow DB and Create Admin User

```bash
docker compose up airflow-init
```

This initializes:

* Metadata database
* Default admin user (`admin/admin`)

---

## 2️⃣ Start All Services

```bash
docker compose up -d
```

---

## 3️⃣ Open Airflow UI

```
http://localhost:8080
```

Credentials:

```
Username: admin
Password: admin
```

---

# 📁 Repository Structure

```
.
├── docker-compose.yml
├── dags/
│   ├── test_pipeline.py
│   ├── test_simple_dag.py
│   └── remote_bash_dag.py
├── logs/
├── plugins/
└── README.md
```

---

# 🧠 Metadata & Persistence

Airflow stores runtime state inside **Postgres**, not inside containers.

This includes:

* Connections
* Variables
* DAG run history
* Task states
* XCom data

The Postgres data is persisted via:

```yaml
volumes:
  postgres-db-volume:
```

Containers can restart safely without losing metadata.

⚠ Data is lost only if you run:

```bash
docker compose down -v
```

---

# 🛠 Sample DAG Examples

---

## ✅ 1️⃣ Basic Sequential DAG

File: `dags/test_simple_dag.py`

Demonstrates:

* PythonOperator
* BashOperator
* Sequential execution

```python
task1 >> task2
```

---

## ✅ 2️⃣ Manual Trigger Only

```python
schedule=None
catchup=False
```

Must be triggered manually via UI.

---

## ✅ 3️⃣ Cron-Based Scheduling (Every Minute)

```python
schedule="* * * * *"
```

Important:

> Start date must align with schedule time.

---

## ✅ 4️⃣ Remote Execution via SSHOperator

This setup supports remote execution (even if the remote host is the same machine).

Example:

```python
from airflow.providers.ssh.operators.ssh import SSHOperator

task = SSHOperator(
    task_id="run_remote_script",
    ssh_conn_id="remote_ssh",
    command="bash /scratch/voggu/airflow-docker/bash_scripts/script1.sh",
)
```

### SSH Connection Setup

Admin → Connections:

| Field     | Value                            |
| --------- | -------------------------------- |
| Conn Id   | remote_ssh                       |
| Conn Type | SSH                              |
| Host      | 172.17.0.1 (Linux Docker bridge) |
| Port      | 22                               |
| Login     | your Linux username              |

---

# ⚠ BashOperator Templating Note (Important)

When directly calling a script:

❌ This fails:

```python
bash_command="/home/user/script.sh"
```

Airflow tries to treat it as a Jinja template.

✅ Correct approaches:

```python
bash_command="bash /home/user/script.sh"
```

or

```python
bash_command="/home/user/script.sh "
```

(Notice trailing space.)

Recommended solution:

```python
bash_command="bash /path/script.sh"
```

---

# 🔁 Conditional Execution via Exit Codes

Airflow automatically controls flow using exit codes:

```bash
exit 0  # success → next task runs
exit 1  # failure → downstream stops
```

Example:

```python
task1 >> task2 >> task3
```

If `task1` fails, `task2` will not execute.

---

# 🕒 Scheduling Examples

| Schedule        | Expression      |
| --------------- | --------------- |
| Manual          | `schedule=None` |
| Every minute    | `"* * * * *"`   |
| Every 5 minutes | `"*/5 * * * *"` |
| Every hour      | `"0 * * * *"`   |
| Daily at 2 AM   | `"0 2 * * *"`   |

---

# 📊 Viewing Logs

### From UI

DAG → Graph View → Click task → Logs

---

### From CLI

```bash
docker compose logs -f airflow-worker
```

Or view local mounted logs:

```
logs/dag_id=...
```

---

# 🧪 Common Commands

Start stack:

```bash
docker compose up -d
```

View logs:

```bash
docker compose logs -f
```

Restart services:

```bash
docker compose restart
```

Stop stack:

```bash
docker compose down
```

Remove volumes (⚠ deletes metadata):

```bash
docker compose down -v
```

---

# 🔐 Production Notes

For production usage:

* Use SSH key authentication instead of passwords
* Use environment variables for connections:

```yaml
AIRFLOW_CONN_REMOTE_SSH=ssh://user@172.17.0.1:22
```

* Backup Postgres metadata regularly:

```bash
docker compose exec postgres pg_dump -U airflow airflow > backup.sql
```

---

# 🎯 What This Project Demonstrates

* Distributed Airflow execution (CeleryExecutor)
* Remote orchestration via SSH
* Conditional task chaining
* Cron scheduling
* Metadata persistence
* Docker-based reproducible environment

---

# 🏆 Next Improvements (Optional)

* Add Flower (Celery monitoring UI)
* Add Prometheus metrics
* External Postgres instead of containerized DB
* Add secrets backend
* Add KubernetesExecutor example

---

# 📝 Notes

* UID inside containers defaults to `50000`
* Connections are stored in Postgres
* Docker volumes ensure metadata persistence
* Logs are mounted locally for debugging

---

# 👨‍💻 Author

Apache Airflow distributed execution example with Docker Compose and CeleryExecutor.

---
