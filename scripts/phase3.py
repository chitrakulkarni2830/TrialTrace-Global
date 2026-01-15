import json
import pandas as pd
import os

# -------------------------------------------------------------------------
# PHASE 3: FORMAT & LOAD
# Goal: Convert the processed JSON list into a CSV file.
# Note: Location flattening removed. Implements CSV Merge (Upsert).
# -------------------------------------------------------------------------

PROCESSED_DATA_FILE = "processed_studies.json"
FINAL_CSV_FILE = "clinical_trials_final.csv"

def convert_to_csv():
    """
    Loads processed studies and updates the CSV (1 row per study).
    """
    if not os.path.exists(PROCESSED_DATA_FILE):
        print(f"[PHASE 3] Error: Work file '{PROCESSED_DATA_FILE}' not found. Run phase2.py first.")
        return

    print(f"[PHASE 3] Loading processed data from '{PROCESSED_DATA_FILE}'...")
    with open(PROCESSED_DATA_FILE, "r") as f:
        studies = json.load(f)
        
    print(f"[PHASE 3] Converting {len(studies)} studies to DataFrame...")
    
    new_df = pd.DataFrame(studies)
    
    if os.path.exists(FINAL_CSV_FILE):
        print(f"[PHASE 3] Found existing '{FINAL_CSV_FILE}'. Merging new data...")
        try:
            existing_df = pd.read_csv(FINAL_CSV_FILE)
            
            # Combine existing and new
            combined_df = pd.concat([existing_df, new_df])
            
            # Deduplicate based on 'NCT ID', keeping the LAST (newest) occurrence
            final_df = combined_df.drop_duplicates(subset=['NCT ID'], keep='last')
            print(f"[PHASE 3] Merged: {len(existing_df)} existing + {len(new_df)} new -> {len(final_df)} unique records.")
        except Exception as e:
            print(f"[PHASE 3] Warning: Could not read existing CSV ({e}). Overwriting...")
            final_df = new_df
    else:
        print(f"[PHASE 3] Creating new file '{FINAL_CSV_FILE}'...")
        final_df = new_df
    
    if not final_df.empty:
        final_df.to_csv(FINAL_CSV_FILE, index=False)
        print(f"[PHASE 3] Success! Final data saved to '{os.path.abspath(FINAL_CSV_FILE)}'")
    else:
        print("[PHASE 3] Warning: Resulting DataFrame is empty.")

if __name__ == "__main__":
    convert_to_csv()
