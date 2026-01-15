import os
import sys

# Add the current directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import phase scripts
import phase1
import phase2
import phase3
import phase4

# -------------------------------------------------------------------------
# PIPELINE ORCHESTRATOR
# Goal: Run the 4 phases using the USER'S SPECIFIC FOLDER STRUCTURE.
# -------------------------------------------------------------------------

def main():
    print("Starting Clinical Trials Data Pipeline...")
    
    # Base Directory = /Users/chitrakulkarni/Clinical_Trials_Biomarker_Tracker/scripts/
    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(scripts_dir) # /Users/chitrakulkarni/Clinical_Trials_Biomarker_Tracker/
    
    # Define Explicit Paths based on User's Setup
    data_dir = os.path.join(project_root, "data")       # For DB and JSONs
    output_dir = os.path.join(project_root, "output")   # For CSV
    
    # 1. JSON (Intermediate) -> data/ folder
    raw_json_path = os.path.join(data_dir, "raw_studies.json")
    processed_json_path = os.path.join(data_dir, "processed_studies.json")
    
    # 2. CSV (Final) -> output/ folder
    final_csv_path = os.path.join(output_dir, "clinical_trials_final.csv")
    
    # 3. DB (Final) -> data/ folder
    db_path = os.path.join(data_dir, "clinical_trials.db")
    
    print(f"Project Root: {project_root}")
    print(f"Database Path: {db_path}")
    print(f"CSV Path: {final_csv_path}")
    
    # ---------------------------------------------------------------------
    # 1. EXTRACT
    # ---------------------------------------------------------------------
    print(f"\n{'='*50}")
    print("Running phase1.py (Extract)...")
    print(f"{'='*50}")
    
    phase1.RAW_DATA_FILE = raw_json_path
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    phase1.fetch_and_save_raw_data()
    
    # ---------------------------------------------------------------------
    # 2. PROCESS
    # ---------------------------------------------------------------------
    print(f"\n{'='*50}")
    print("Running phase2.py (Process)...")
    print(f"{'='*50}")
    
    phase2.RAW_DATA_FILE = raw_json_path
    phase2.PROCESSED_DATA_FILE = processed_json_path
    
    phase2.process_data()
    
    # ---------------------------------------------------------------------
    # 3. FLATTEN (Merge CSV)
    # ---------------------------------------------------------------------
    print(f"\n{'='*50}")
    print("Running phase3.py (CSV Merge)...")
    print(f"{'='*50}")
    
    phase3.PROCESSED_DATA_FILE = processed_json_path
    phase3.FINAL_CSV_FILE = final_csv_path
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    phase3.convert_to_csv()
    
    # ---------------------------------------------------------------------
    # 4. LOAD (SQL Upsert)
    # ---------------------------------------------------------------------
    print(f"\n{'='*50}")
    print("Running phase4.py (SQL Upsert)...")
    print(f"{'='*50}")
    
    phase4.FINAL_CSV_FILE = final_csv_path
    phase4.DB_FILE = db_path
    
    phase4.export_to_sql()
    
    # ---------------------------------------------------------------------
    # 5. CLEANUP
    # ---------------------------------------------------------------------
    print(f"\n{'='*50}")
    print("CLEANING UP...")
    print(f"{'='*50}")
    
    files_to_remove = [raw_json_path, processed_json_path]
    
    for filepath in files_to_remove:
        if os.path.exists(filepath):
            try:
                os.remove(filepath)
                print(f"Removed '{os.path.basename(filepath)}'")
            except Exception as e:
                print(f"Warning: Could not remove '{filepath}': {e}")
    
    print(f"\n{'='*50}")
    print("PIPELINE COMPLETE")
    print(f"{'='*50}")

if __name__ == "__main__":
    main()
