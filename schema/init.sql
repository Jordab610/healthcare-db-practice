-- Run this script first, before loading any data.
-- It creates the 'patients' table that matches the cleaned CSV columns.

-- If you need to start fresh, this drops the old table before recreating it.
-- WARNING: this deletes all existing data in the table.
DROP TABLE IF EXISTS patients;

CREATE TABLE patients (
    id                 SERIAL PRIMARY KEY,   -- auto-generated unique ID for each row
    name               TEXT,
    age                INTEGER,
    gender             TEXT,
    blood_type         TEXT,
    medical_condition  TEXT,
    date_of_admission  DATE,
    doctor             TEXT,
    hospital           TEXT,
    insurance_provider TEXT,
    billing_amount     NUMERIC(12, 2),       -- large enough for any realistic dollar amount
    room_number        INTEGER,
    admission_type     TEXT,
    discharge_date     DATE,
    medication         TEXT,
    test_results       TEXT
);
