import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os

# -------------------------------------------------------------------------
# VISUALIZATION
# Goal: Create amazing plots using Matplotlib & Seaborn
# -------------------------------------------------------------------------

DB_FILE = "clinical_trials.db"
OUTPUT_DIR = "plots"

def set_style():
    """Sets a professional plot style."""
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        'figure.figsize': (12, 6),
        'axes.titlesize': 16,
        'axes.labelsize': 14,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'legend.fontsize': 12,
        'font.family': 'sans-serif'
    })

def plot_top_sponsors(df):
    """Bar chart of top 10 sponsors."""
    print("Generating: Top Sponsors Plot...")
    
    top_sponsors = df['Sponsor'].value_counts().head(10).reset_index()
    top_sponsors.columns = ['Sponsor', 'Count']
    
    plt.figure(figsize=(12, 8))
    ax = sns.barplot(data=top_sponsors, y='Sponsor', x='Count', hue='Sponsor', palette='viridis', legend=False)
    
    plt.title('Top 10 Clinical Trial Sponsors (Biomarker Research)', fontweight='bold')
    plt.xlabel('Number of Studies')
    plt.ylabel('')
    
    # Add value labels
    for i in ax.containers:
        ax.bar_label(i, padding=3)
        
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/top_sponsors.png", dpi=300)
    plt.close()

def plot_phase_distribution(df):
    """Donut chart of Phase distribution."""
    print("Generating: Phase Distribution Plot...")
    
    phase_counts = df['Phase'].value_counts()
    
    plt.figure(figsize=(10, 10))
    # Using a custom color palette
    colors = sns.color_palette('pastel')[0:len(phase_counts)]
    
    plt.pie(phase_counts, labels=phase_counts.index, autopct='%1.1f%%', startangle=140, colors=colors, pctdistance=0.85, textprops={'fontsize': 12})
    
    # Draw a circle at the center of pie to make it look like a donut
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    
    plt.title('Distribution of Clinical Trial Phases', fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/phase_distribution.png", dpi=300)
    plt.close()

def plot_enrollment_by_phase(df):
    """Box plot of Enrollment counts by Phase (Log Scale)."""
    print("Generating: Enrollment by Phase Plot...")
    
    # Filter out missing enrollment and extreme outliers for visualization focus if needed
    # But for a box plot, log scale handles wide ranges well.
    plot_df = df.dropna(subset=['Enrollment Count', 'Phase']).copy()
    
    plt.figure(figsize=(14, 8))
    
    # Box plot
    sns.boxplot(data=plot_df, x='Phase', y='Enrollment Count', hue='Phase', palette="Set3", legend=False)
    
    plt.yscale('log') # Log scale because enrollment numbers vary wildly
    plt.title('Enrollment Distribution by Phase (Log Scale)', fontweight='bold')
    plt.ylabel('Enrollment Count (Log Scale)')
    plt.xlabel('Phase')
    plt.grid(True, which="both", ls="-", alpha=0.2)
    
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/enrollment_by_phase.png", dpi=300)
    plt.close()

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    # Load data
    if os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        df = pd.read_sql_query("SELECT * FROM trials", conn)
        conn.close()
    elif os.path.exists("clinical_trials_final.csv"):
        df = pd.read_csv("clinical_trials_final.csv")
    else:
        print("Error: No data found. Run the pipeline first.")
        return

    set_style()
    
    plot_top_sponsors(df)
    plot_phase_distribution(df)
    plot_enrollment_by_phase(df)
    
    print(f"\nSuccess! 3 plots saved in the '{OUTPUT_DIR}' directory.")

if __name__ == "__main__":
    main()
