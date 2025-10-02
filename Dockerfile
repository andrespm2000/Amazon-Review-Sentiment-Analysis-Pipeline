FROM apache/airflow:2.8.3

# Instalar dependencias del sistema
USER root
RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Cambiar al usuario airflow
USER airflow

COPY requirements.txt /opt/airflow/

# Instalar dependencias de Python
RUN pip install --no-cache-dir --upgrade pip 
RUN pip install --no-cache-dir "apache-airflow-providers-databricks==3.3.0" --force-reinstall
RUN pip install --no-cache-dir -r /opt/airflow/requirements.txt

# Crear directorio para scripts
USER root
RUN mkdir -p /opt/airflow/scripts && \
    chown -R airflow:airflow /opt/airflow/scripts

USER airflow