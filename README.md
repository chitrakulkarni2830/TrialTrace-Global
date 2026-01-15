# 🧬 Clinical Trials Biomarker Tracker

![Project Header](images/header.png)

> **Unlock insights from ClinicalTrials.gov with a robust, automated ETL pipeline.**
> *Focusing on: PD-L1, HER2, BRCA1, EGFR*

---

## 🚀 Overview

This user-friendly, professional-grade **Data Engineering Pipeline** extracts, processes, and analyzes global clinical trial data. It seamlessy bridges the gap between raw API data and actionable insights in **Tableau** and **SQL**.

**Key Capabilities:**
*   **Extract**: Fetches thousands of live studies via ClinicalTrials.gov API v2.
*   **Transform**: Cleanses data, filters for Phase 2/3, and standardizes fields.
*   **Load**:
    *   **SQL**: Upserts data into an SQLite database (`clinical_trials.db`) with duplicate prevention.
    *   **CSV**: Merges new data with existing datasets for Tableau visualization.
*   **Analyze**: Built-in SQL analytics and Matplotlib visualizations.

---

## 🏗️ Architecture

![Pipeline Architecture](images/architecture.png)

The pipeline uses a modular Python-based ETL approach:
1.  **Phase 1 (Extract)**: Queries the API and saves raw JSON.
2.  **Phase 2 (Process)**: Filters for Phase 2/3 studies and cleanses the data.
3.  **Phase 3 (Flatten)**: Formats the data and merges it into one master CSV (`output/`).
4.  **Phase 4 (Load)**: Upserts the records into a Persistent SQLite Database (`data/`).

---

## 📊 Analytics Dashboard

Get ready to build dashboards like this using the `output/clinical_trials_final.csv`:

![Dashboard Preview](images/dashboard.png)

---

## 📂 Project Structure

```text
Clinical_Trials_Biomarker_Tracker/
├── 📂 data/                 # STORAGE (DB & JSONs)
│   ├── clinical_trials.db   # SQL Database (Table: 'trials')
│   ├── raw_studies.json     # Intermediate raw data (auto-cleaned)
│   └── processed_studies.json
├── 📂 output/               # REPORTING
│   └── clinical_trials_final.csv # Tableau-ready dataset
├── 📂 images/               # ASSETS
│   ├── header.png
│   ├── architecture.png
│   └── dashboard.png
├── 📂 scripts/              # SOURCE CODE
│   ├── phase1.py            # API Extraction
│   ├── phase2.py            # Data Processing
│   ├── phase3.py            # CSV Merge
│   ├── phase4.py            # SQL Upsert
│   ├── run_pipeline.py      # Orchestrator (Run this!)
└── 📜 README.md             # This file
```

---

## ⚡ Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Pipeline
Execute the master orchestrator to run all phases sequentially. It respects your existing data!
```bash
python scripts/run_pipeline.py
```
*   *Note: This script cleans up temporary files automatically.*

### 3. Analyze
*   **SQL**: Connect to `data/clinical_trials.db` using DBeaver or another SQL client.
*   **Tableau**: Connect to `output/clinical_trials_final.csv`.


