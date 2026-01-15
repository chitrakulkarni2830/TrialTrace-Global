import json
import os

# -------------------------------------------------------------------------
# PHASE 2: PROCESS (TRANSFORM PART 1)
# Goal: Load raw data, filter by Phase, and simplify the JSON structure.
# -------------------------------------------------------------------------

# Determine Data Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))

RAW_DATA_FILE = os.path.join(DATA_DIR, "raw_studies.json")
PROCESSED_DATA_FILE = os.path.join(DATA_DIR, "processed_studies.json")

TARGET_PHASES = ["PHASE2", "PHASE3"]

def process_data():
    """
    Loads raw studies, filters them by phase, extracts key fields, and saves to a new file.
    """
    if not os.path.exists(RAW_DATA_FILE):
        print(f"[PHASE 2] Error: Work file '{RAW_DATA_FILE}' not found. Run Phase 1 first.")
        return

    print(f"[PHASE 2] Loading raw data from '{RAW_DATA_FILE}'...")
    with open(RAW_DATA_FILE, "r") as f:
        raw_studies = json.load(f)
        
    print(f"[PHASE 2] Raw studies count: {len(raw_studies)}")
    
    processed_studies = []
    
    for study in raw_studies:
        protocol = study.get("protocolSection", {})
        
        # 4. Design (Phase Filtering)
        design = protocol.get("designModule", {})
        phases = design.get("phases", [])
        
        # Client-side filtering check
        if not any(p in TARGET_PHASES for p in phases):
            continue
            
        phase_str = ", ".join(phases) if phases else "N/A"
        
        # Extract other fields
        ident = protocol.get("identificationModule", {})
        nct_id = ident.get("nctId")
        title = ident.get("briefTitle")
        
        sponsor_mod = protocol.get("sponsorCollaboratorsModule", {})
        sponsor_name = sponsor_mod.get("leadSponsor", {}).get("name")
        
        status_mod = protocol.get("statusModule", {})
        overall_status = status_mod.get("overallStatus")
        
        enrollment_info = design.get("enrollmentInfo", {})
        enrollment_count = enrollment_info.get("count")
        enrollment_type = enrollment_info.get("type")
        
        # Create a simplified dictionary
        processed_study = {
            "NCT ID": nct_id,
            "Study Title": title,
            "Sponsor": sponsor_name,
            "Phase": phase_str,
            "Status": overall_status,
            "Enrollment Count": enrollment_count,
            "Enrollment Type": enrollment_type
        }
        
        processed_studies.append(processed_study)
        
    print(f"[PHASE 2] Filtering complete. Studies remaining: {len(processed_studies)}")
    
    # Save processed data
    with open(PROCESSED_DATA_FILE, "w") as f:
        json.dump(processed_studies, f, indent=4)
        
    print(f"[PHASE 2] Processed data saved to '{PROCESSED_DATA_FILE}'")

if __name__ == "__main__":
    process_data()
