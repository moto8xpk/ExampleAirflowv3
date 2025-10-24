from datetime import datetime
from airflow.decorators import dag, task
@dag(dag_id="probe_v3", start_date=datetime(2024,1,1), schedule=None, catchup=False)
def d():
    @task
    def hello(): print("ok")
    hello()
d()
