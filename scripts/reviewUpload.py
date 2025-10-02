from datasets import load_dataset
import json
import requests
import os

# Databricks workspace and API configuration
DOMAIN = os.getenv('DATABRICKS_DOMAIN')
TOKEN = os.getenv('DATABRICKS_TOKEN')
BASE_URL = f'https://{DOMAIN}/api/2.0'

def create_volume(catalog, schema, volume_name):
    url_get = f"{BASE_URL}/unity-catalog/volumes/{catalog}.{schema}.{volume_name}"
    response_get = requests.get(
        url_get,
        headers={'Authorization': f'Bearer {TOKEN}'}
    )
    if response_get.status_code == 200:
        return "Volume already exists."

    url_create = f"{BASE_URL}/unity-catalog/volumes"
    body = {
        "name": volume_name,
        "catalog_name": catalog,
        "schema_name": schema,
        "volume_type": "MANAGED"
    }
    response_create = requests.post(
        url_create,
        headers={'Authorization': f'Bearer {TOKEN}'},
        json=body
    )
    return response_create.json()

def upload_to_volume(catalog, schema, volume_name, file_name, local_file):
    volume_path = f"Volumes/{catalog}/{schema}/{volume_name}/reviews_sample.json"
    url = f"https://{DOMAIN}/api/2.0/fs/files/{volume_path}"
    with open(local_file, "rb") as f:
        file_data = f.read()
        response = requests.put(
            url,
            headers={'Authorization': f'Bearer {TOKEN}',
                     'Content-Type': 'application/octet-stream'},
            data=file_data
        )
    return response

def load_data():
    # Load Amazon reviews dataset (cell phones & accessories category)
    reviewDataset = load_dataset("McAuley-Lab/Amazon-Reviews-2023", "raw_review_Cell_Phones_and_Accessories", trust_remote_code=True)

    # Save a sample of 100 reviews to a local JSON file
    with open("reviews_sample.json", "w", encoding="utf-8") as f:
        json.dump(reviewDataset['full'][:100], f, ensure_ascii=False)
    
    # Set catalog, schema, and volume names
    catalog = "main"
    schema = "default"  
    volume_name = "reviews_volume"

    # Create the volume if it doesn't exist
    volume_response = create_volume(catalog, schema, volume_name)
    print("Volume response:", volume_response)

    # Upload the sample reviews file to the Databricks volume
    upload_response = upload_to_volume(catalog, schema, volume_name, "reviews_sample.json", "reviews_sample.json")
    print("Upload response:", upload_response)