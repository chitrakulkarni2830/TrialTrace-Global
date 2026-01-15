import requests
import json
import time
import os

# -------------------------------------------------------------------------
# PHASE 1: EXTRACT
# Goal: Fetch raw data from the API and save it to a file.
# -------------------------------------------------------------------------

API_URL = "https://clinicaltrials.gov/api/v2/studies"
TARGET_BIOMARKERS = ["PD-L1", "HER2", "BRCA1", "EGFR"]
TARGET_STATUSES = ["RECRUITING", "ACTIVE_NOT_RECRUITING", "NOT_YET_RECRUITING"]

# Determine Data Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

RAW_DATA_FILE = os.path.join(DATA_DIR, "raw_studies.json")

def fetch_and_save_raw_data():
    """
    Fetches all matching studies from the API and saves the raw list of dictionary objects to a JSON file.
    """
    all_studies = []
    
    # Construct the query term (OR logic for biomarkers)
    query_term = " OR ".join(TARGET_BIOMARKERS)
    
    params = {
        "query.term": query_term,
        "filter.overallStatus": ",".join(TARGET_STATUSES),
        "pageSize": 100
    }

    next_page_token = None
    page_count = 0
    
    print(f"[PHASE 1] Starting API extraction for biomarkers: {query_term}...")
    
    while True:
        if next_page_token:
            params["pageToken"] = next_page_token
            
        try:
            response = requests.get(API_URL, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            studies = data.get("studies", [])
            all_studies.extend(studies)
            
            page_count += 1
            print(f"   Fetched page {page_count}: {len(studies)} studies. Total so far: {len(all_studies)}")
            
            next_page_token = data.get("nextPageToken")
            if not next_page_token:
                break
                
            time.sleep(0.5) # Rate limiting
            
        except requests.exceptions.RequestException as e:
            print(f"   Error fetching data: {e}")
            if e.response is not None:
                print(f"   Response Body: {e.response.text}")
            break
            
    print(f"[PHASE 1] Extraction complete. Total studies found: {len(all_studies)}")
    
    # Save to JSON
    with open(RAW_DATA_FILE, "w") as f:
        json.dump(all_studies, f, indent=4)
        
    print(f"[PHASE 1] Raw data saved to '{RAW_DATA_FILE}'")

if __name__ == "__main__":
    fetch_and_save_raw_data()
