"""
queries.py
A collection of reusable query functions for exploring the patients table.

How to run all queries at once:
    python queries.py

How to use a single function in another script:
    from queries import get_patients_by_condition
    get_patients_by_condition("Diabetes")
"""

from db_connection import get_connection


def get_patients_by_condition(condition):
    """
    Returns all patients with a specific medical condition.
    Example: get_patients_by_condition("Diabetes")
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT name, age, gender, doctor, hospital
        FROM patients
        WHERE LOWER(medical_condition) = LOWER(%s)
        """,
        (condition,),  # the trailing comma makes this a tuple, which psycopg2 requires
    )

    rows = cursor.fetchall()
    print(f"\n--- Patients with condition: {condition} ---")
    for row in rows:
        print(row)

    cursor.close()
    conn.close()


def get_avg_billing_by_insurance():
    """
    Returns the average billing amount grouped by insurance provider,
    ordered from highest to lowest.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT insurance_provider, ROUND(AVG(billing_amount), 2) AS avg_billing
        FROM patients
        GROUP BY insurance_provider
        ORDER BY avg_billing DESC
        """
    )

    rows = cursor.fetchall()
    print("\n--- Average Billing by Insurance Provider ---")
    for row in rows:
        print(f"{row[0]}: ${row[1]}")

    cursor.close()
    conn.close()


def get_admissions_by_month():
    """
    Returns the number of admissions per month, ordered chronologically.
    EXTRACT pulls the year and month out of the date_of_admission column.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            EXTRACT(YEAR  FROM date_of_admission) AS year,
            EXTRACT(MONTH FROM date_of_admission) AS month,
            COUNT(*) AS total_admissions
        FROM patients
        GROUP BY year, month
        ORDER BY year, month
        """
    )

    rows = cursor.fetchall()
    print("\n--- Admissions by Month ---")
    for row in rows:
        print(f"{int(row[0])}-{int(row[1]):02d}: {row[2]} admissions")

    cursor.close()
    conn.close()


def get_patients_with_abnormal_results():
    """
    Returns all patients whose test results were flagged as Abnormal.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT name, age, medical_condition, doctor, test_results
        FROM patients
        WHERE LOWER(test_results) = 'abnormal'
        """
    )

    rows = cursor.fetchall()
    print("\n--- Patients with Abnormal Test Results ---")
    for row in rows:
        print(row)

    cursor.close()
    conn.close()


def get_top_doctors_by_patient_count():
    """
    Returns doctors ranked by how many patients they have, highest first.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT doctor, COUNT(*) AS patient_count
        FROM patients
        GROUP BY doctor
        ORDER BY patient_count DESC
        LIMIT 10
        """
    )

    rows = cursor.fetchall()
    print("\n--- Top 10 Doctors by Patient Count ---")
    for i, row in enumerate(rows, start=1):
        print(f"{i}. {row[0]} — {row[1]} patients")

    cursor.close()
    conn.close()


# Runs all five queries when you execute this file directly
if __name__ == "__main__":
    get_patients_by_condition("Diabetes")
    get_avg_billing_by_insurance()
    get_admissions_by_month()
    get_patients_with_abnormal_results()
    get_top_doctors_by_patient_count()
