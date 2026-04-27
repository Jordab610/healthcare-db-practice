"""
clean_data.py
Reads the raw Kaggle CSV, cleans it, and saves a new file called healthcare_clean.csv.

Run this before load_data.py:
    python clean_data.py
"""

import pandas as pd

# --- File paths ---
INPUT_FILE = "../healthcare_dataset.csv"   # the raw file downloaded from Kaggle
OUTPUT_FILE = "../healthcare_clean.csv"    # the cleaned file we will produce


def clean_data(input_path, output_path):

    # Step 1: Load the raw CSV into a DataFrame
    # A DataFrame is like a spreadsheet in Python — rows and columns you can manipulate.
    df = pd.read_csv(input_path)
    print(f"Loaded {len(df)} rows from {input_path}")

    # Step 2: Rename columns to snake_case so they match the SQL table
    # str.strip() removes any accidental leading/trailing spaces in column names
    # str.lower() lowercases everything
    # str.replace(" ", "_") swaps spaces for underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Step 3: Strip whitespace from every text column
    # Some cells may have been exported with a leading or trailing space.
    # We only apply this to columns that hold text (object dtype), not numbers or dates.
    text_columns = df.select_dtypes(include="object").columns
    df[text_columns] = df[text_columns].apply(lambda col: col.str.strip())

    # Step 4: Standardize date columns to YYYY-MM-DD format
    # PostgreSQL's DATE type expects this format.
    # errors="coerce" turns any value that can't be parsed into NaT (a null for dates)
    # instead of crashing the whole script.
    date_columns = ["date_of_admission", "discharge_date"]
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors="coerce").dt.strftime("%Y-%m-%d")

    # Step 5: Remove fully duplicate rows
    # If the same patient record appears twice, we only keep one copy.
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    print(f"Removed {before - after} duplicate rows")

    # Step 6: Handle missing values
    # For text columns, fill blanks with "Unknown" so the DB gets a string, not NULL.
    # For numeric columns, fill blanks with 0 as a safe neutral default.
    df[text_columns] = df[text_columns].fillna("Unknown")
    numeric_columns = df.select_dtypes(include="number").columns
    df[numeric_columns] = df[numeric_columns].fillna(0)

    # Step 7: Save the cleaned data to a new CSV file
    # index=False prevents pandas from writing the row numbers as an extra column.
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path} ({len(df)} rows)")


if __name__ == "__main__":
    clean_data(INPUT_FILE, OUTPUT_FILE)
