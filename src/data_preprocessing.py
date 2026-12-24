"""
Data preprocessing module.

This file is used to load, clean, and prepare
the claims dataset for machine learning.
"""

# TODO: Add data preprocessing functions here.
import pandas as pd
from pathlib import Path

# Get the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Dataset folder
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def load_training_data():

    files = {
        "provider_labels": "Train-1542865627584.csv",
        "beneficiaries": "Train_Beneficiarydata-1542865627584.csv",
        "inpatient": "Train_Inpatientdata-1542865627584.csv",
        "outpatient": "Train_Outpatientdata-1542865627584.csv"
    }

    datasets = {}

    for name, filename in files.items():

        file_path = RAW_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        df = pd.read_csv(file_path, low_memory=False)

        datasets[name] = df

        print(f"\nLoaded: {filename}")
        print("Shape:", df.shape)

    return datasets
def inspect_datasets(datasets):

    for name, df in datasets.items():

        print("\n" + "=" * 50)
        print("DATASET:", name)
        print("=" * 50)

        print("\nRows and columns:")
        print(df.shape)

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        missing = df.isnull().sum()
        print(missing[missing > 0].sort_values(ascending=False))

        print("\nDuplicate rows:")
        print(df.duplicated().sum())

if __name__ == "__main__":

    data = load_training_data()

    print("\nProvider labels:")
    print(data["provider_labels"].head())

    print("\nInpatient claims:")
    print(data["inpatient"].head())

    print("\nOutpatient claims:")
    print(data["outpatient"].head())