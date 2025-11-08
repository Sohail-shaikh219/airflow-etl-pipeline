# Apache Airflow ETL Pipeline
Author: Sohail Shaikh

## Overview
This project demonstrates a simple **ETL pipeline** using **Apache Airflow**.

### Steps performed
1. **Extract** data from `data/sales.csv`
2. **Transform** it by calculating total sales per category
3. **Load** the result into `data/sales_summary.csv`

## Files
- dags/etl_sales_pipeline.py
- data/sales.csv
- data/sales_summary.csv
- screenshots/ (Airflow proof)
- requirements.txt

## Run Instructions
1. Clone repo  
2. Create venv → `python3 -m venv airflow_env`  
3. Activate → `source airflow_env/bin/activate`  
4. Install deps → `pip install -r requirements.txt`  
5. Run webserver & scheduler  

cd ~/airflow_project

# Create .gitignore
cat > .gitignore <<'EOF'
airflow_env/
__pycache__/
*.pyc
*.sqlite3
/home/sohail/airflow/airflow.db
logs/

## 📸 Project Screenshots
Here are some visuals from the Airflow ETL pipeline execution:

- Airflow Dashboard
- DAG Graph View
- Task Logs (Transform Data)
- Output CSV Result

