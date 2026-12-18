
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "Data" / "Raw Data"
REPORT_DIR = BASE_DIR / "Reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Find all CSV files
csv_files = list(RAW_DIR.glob("*.csv"))

if not csv_files:
    print("No CSV files found in data/raw folder.")
else:
    summary = []

    for file in csv_files:
        try:
            df = pd.read_csv(file)

            summary.append({
                "File Name": file.name,
                "Rows": len(df),
                "Columns": len(df.columns),
                "Missing Values": int(df.isnull().sum().sum()),
                "Duplicate Rows": int(df.duplicated().sum())
            })

            print(f"\nLoaded: {file.name}")
            print("Shape:", df.shape)
            print(df.head())

        except Exception as error:
            print(f"Error reading {file.name}: {error}")

    if summary:
        summary_df = pd.DataFrame(summary)
        output_file = REPORT_DIR / "data_quality_summary.csv"
        summary_df.to_csv(output_file, index=False)

        print("\nData ingestion completed!")
        print("Total CSV files processed:", len(summary_df))
        print("Summary saved to:", output_file)
