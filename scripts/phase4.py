import pandas as pd
import sqlite3
import os

# -------------------------------------------------------------------------
# PHASE 4: LOAD (SQL)
# Goal: Load the flattened CSV data into a SQLite database.
# Note: Implements UPSERT (Update or Insert) to prevent table wiping.
# -------------------------------------------------------------------------

FINAL_CSV_FILE = "clinical_trials_final.csv"
DB_FILE = "clinical_trials.db"
TABLE_NAME = "trials"

def export_to_sql():
    """
    Reads the CSV and writes it to a SQLite database using UPSERT.
    """
    if not os.path.exists(FINAL_CSV_FILE):
        print(f"[PHASE 4] Error: Input file '{FINAL_CSV_FILE}' not found. Run phase3.py first.")
        return

    print(f"[PHASE 4] Loading CSV data from '{FINAL_CSV_FILE}'...")
    df = pd.read_csv(FINAL_CSV_FILE)
    
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    print(f"[PHASE 4] Connected to database '{DB_FILE}'")
    
    # 0. (Removed DROP TABLE to persist data per user request)
    
    # 1. Create Table if it doesn't exist (Define Primary Key!)
    create_table_sql = f"""
    CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
        "NCT ID" TEXT PRIMARY KEY,
        "Study Title" TEXT,
        "Sponsor" TEXT,
        "Phase" TEXT,
        "Status" TEXT,
        "Enrollment Count" REAL,
        "Enrollment Type" TEXT
    );
    """
    cursor.execute(create_table_sql)
    
    # 2. Prepare Data for Insertion
    # Convert DataFrame to list of tuples
    data_to_insert = df.to_records(index=False).tolist()
    
    # 3. Executemany with INSERT OR REPLACE (Upsert)
    insert_sql = f"""
    INSERT OR REPLACE INTO {TABLE_NAME} 
    ("NCT ID", "Study Title", "Sponsor", "Phase", "Status", "Enrollment Count", "Enrollment Type")
    VALUES (?, ?, ?, ?, ?, ?, ?);
    """
    
    try:
        cursor.executemany(insert_sql, data_to_insert)
        conn.commit()
        print(f"[PHASE 4] Success! Processed {len(data_to_insert)} rows.")
        print(f"[PHASE 4] Data saved/updated in table '{TABLE_NAME}'")
        
        # Check total count
        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        count = cursor.fetchone()[0]
        print(f"[PHASE 4] Total unique studies in database: {count}")
        
    except sqlite3.Error as e:
        print(f"[PHASE 4] SQL Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    export_to_sql()
