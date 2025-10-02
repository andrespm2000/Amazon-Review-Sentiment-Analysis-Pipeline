from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from airflow.utils.dates import days_ago
import os

# Importar desde la nueva ruta
import sys
sys.path.append('/opt/airflow/scripts')
from reviewUpload import load_data

default_args = {
    'owner': 'tu_equipo',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
    'start_date': days_ago(1),
}

dag = DAG(
    'reviewPipeline',
    default_args=default_args,
    description='Pipeline completo con Databricks y Streamlit',
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=['databricks', 'etl', 'streamlit'],
)

# Tarea 1: Cargar datos
task_load_data = PythonOperator(
    task_id='load_data_to_databricks',
    python_callable=load_data,
    dag=dag,
)

# Tarea 2: Ejecutar job de Databricks
task_run_databricks_job = DatabricksRunNowOperator(
    task_id='run_existing_databricks_job',
    databricks_conn_id='databricks_default',
    job_id=os.getenv('DATABRICKS_JOB_ID'),
    dag=dag,
)

# Tarea 3: Ejecutar Streamlit
task_visualize_data = BashOperator(
    task_id='run_streamlit_visualization',
    bash_command='cd /opt/airflow/scripts && streamlit run sentimentVisualizer.py --server.headless=true --server.port=8502',
    dag=dag,
)

task_load_data >> task_run_databricks_job >> task_visualize_data