# Airflow Databricks Sentiment Analysis Pipeline
![image](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=Databricks&logoColor=white)
![image](https://img.shields.io/badge/Python-FFD43B?style=for-the-badge&logo=python&logoColor=blue)
![image](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=Apache%20Airflow&logoColor=white)
![image](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![image](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)
## 📋 Description

This project implements a complete data pipeline using Apache Airflow that automates the process of sentiment analysis for product reviews. The pipeline consists of three main stages:

1. **Data Ingestion**: Downloads product reviews and uploads them to Databricks
2. **Databricks Processing**: Runs a Databricks job for sentiment analysis with PySpark and VADER
3. **Visualization**: Generates interactive dashboards with Streamlit

## 🏗️ Architecture

```
Airflow DAG → Data Upload → Databricks Job → Streamlit Dashboard
     ↓            ↓              ↓               ↓
reviewPipeline → reviewUpload → Databricks → sentimentVisualizer
```

## 📁 Project Structure

```
airflow/
├── dags/
│   └── reviewPipeline.py          # Main Airflow DAG
├── databricks_notebook/
│   └── Review Data Processing.ipynb          # Databricks notebook for sentiment analysis
├── scripts/
│   ├── reviewUpload.py            # Data upload script
│   └── sentimentVisualizer.py     # Streamlit dashboard
├── docker-compose.yml             # Docker configuration
├── Dockerfile                     # Custom image
├── requirements.txt               # Python dependencies
├── .env.example                   # Example environment variables
└── README.md                      # This file
```

## 🚀 Installation and Configuration

### Prerequisites

- Docker and Docker Compose
- Databricks account
- Databricks access token

### 1. Clone the repository

```bash
git clone <repository-url>
cd airflow-databricks-pipeline
```

### 2. Configure environment variables

```bash
# Copy example file
cp .env.example .env

# Edit .env with your credentials
nano .env
```

Contents of `.env`:
```bash
DATABRICKS_DOMAIN=your-domain.databricks.com
DATABRICKS_TOKEN=your-access-token
DATABRICKS_HTTP_PATH=your-http-path
DATABRICKS_JOB_ID=your-job-id
```

### 3. Build and run with Docker

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Verify everything is running
docker-compose logs -f airflow-webserver
```

### 4. Configure Databricks connection in Airflow

1. Open the Airflow UI: http://localhost:8080
2. Go to **Admin** > **Connections**
3. Add a new connection:
   - **Connection ID**: `databricks_default`
   - **Connection Type**: `Databricks`
   - **Host**: `https://your-domain.databricks.com`
   - **Token**: Your personal access token

### 5. Enable the DAG

1. In the Airflow UI, find the DAG `reviewPipeline`
2. Toggle the DAG to active
3. Trigger manually or wait for the scheduled run

## 🔧 Databricks Configuration

### Requirements on Databricks

You must have a job configured for sentiment processing

### Expected structure in Databricks

- **Input tables**: Data uploaded to the `reviews_volume` storage
- **Output tables**:
  - `workspace.default.product_sentiment`
  - `workspace.default.user_sentiment`

## 📊 Visualization Dashboard

The Streamlit dashboard includes:

- **Average sentiment per product**: Horizontal bar chart
![Chart 1](images/img1.PNG)
- **Sentiment distribution by user**: Histogram
![Chart 2](images/img2.PNG)
- **Top 10 best and worst rated products**: Side-by-side comparison
![Chart 3](images/img3.PNG)

## 🔄 Execution Flow

1. **Task 1 - Data Upload**:
   - Download Amazon reviews dataset
   - Create Databricks volume if it does not exist
   - Upload data to Unity Catalog volume

2. **Task 2 - Processing**:
   - Run existing Databricks job
   - Perform sentiment analysis
   - Generate result tables

3. **Task 3 - Visualization**:
   - Connect to Databricks SQL Warehouse
   - Query processed results
   - Generate interactive dashboard

## 📝 License

This project is for demonstration purposes.