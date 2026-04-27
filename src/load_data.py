"""
load_data.py
Reads the cleaned CSV and inserts all rows into the PostgreSQL patients table.

Run order:
    1. python clean_data.py       (produces healthcare_clean.csv)
    2. Run schema/init.sql        (creates the patients table)
    3. python load_data.py        (loads the data into the table)
"""

import pandas as pd
from db_connection import get_connection

CLEAN_FILE = "../healthcare_clean.csv"


def load_data(filepath):

    # Read the cleaned CSV into a DataFrame
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows from {filepath}")

    conn = get_connection()

    # A cursor is the object you use to send SQL commands through the connection.
    cursor = conn.cursor()

    # Loop through each row in the DataFrame and insert it into the database.
    # itertuples() is faster than iterrows() for large files.
    for row in df.itertuples(index=False):
        cursor.execute(
            """
            INSERT INTO patients (
                name, age, gender, blood_type, medical_condition,
                date_of_admission, doctor, hospital, insurance_provider,
                billing_amount, room_number, admission_type, discharge_date,
                medication, test_results
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                row.name, row.age, row.gender, row.blood_type, row.medical_condition,
                row.date_of_admission, row.doctor, row.hospital, row.insurance_provider,
                row.billing_amount, row.room_number, row.admission_type, row.discharge_date,
                row.medication, row.test_results,
            ),
        )

    # commit() saves all the inserts to the database permanently.
    # Without this line, the inserts would be lost when the script ends.
    conn.commit()
    print(f"Successfully inserted {len(df)} rows into the patients table.")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    load_data(CLEAN_FILE)
