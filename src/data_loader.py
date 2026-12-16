
from pathlib import Path
import pandas as pd


RAW_DATA_DIR = Path("data/raw")
PROCESSED_DATA_DIR = Path("data/processed")


def load_ledger(file_path):
    """Load a CSV or Excel ledger file."""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)

    elif file_path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Only CSV and Excel files are supported.")

    return df


def inspect_ledger(df):
    """Display basic information about a ledger."""
    print("\n--- Ledger Inspection ---")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print("\nMissing values:")
    print(df.isnull().sum())

    return df


def process_all_ledgers():
    """Load all supported ledger files from the raw folder."""
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    supported_extensions = {".csv", ".xlsx", ".xls"}

    files = [
        file for file in RAW_DATA_DIR.iterdir()
        if file.is_file() and file.suffix.lower() in supported_extensions
    ]

    if not files:
        print("No ledger files found in data/raw.")
        return

    for file in files:
        try:
            df = load_ledger(file)
            inspect_ledger(df)

            output_file = PROCESSED_DATA_DIR / f"{file.stem}_inspected.csv"
            df.to_csv(output_file, index=False)

            print(f"Saved: {output_file}")

        except Exception as error:
            print(f"Could not process {file.name}: {error}")


if __name__ == "__main__":
    process_all_ledgers()
