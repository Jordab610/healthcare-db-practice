# Healthcare DB Practice

A beginner-friendly project for learning PostgreSQL, data cleaning with Python, and querying with Beekeeper Studio using a real-world healthcare dataset from Kaggle.

---

## What This Project Does

1. Takes a raw CSV of patient records from Kaggle
2. Cleans and standardizes the data using Python and pandas
3. Loads it into a local PostgreSQL database
4. Lets you explore the data using SQL queries in Python or Beekeeper Studio

---

## Dataset

Download the dataset from Kaggle before running anything:
https://www.kaggle.com/datasets/prasad22/healthcare-dataset

Save the downloaded file as `healthcare_dataset.csv` in the root of this project folder.

---

## Project Structure

```
healthcare-db-practice/
├── README.md
├── requirements.txt
├── .env.example
├── schema/
│   └── init.sql          # Creates the patients table in PostgreSQL
└── src/
    ├── db_connection.py  # Opens a connection to the database
    ├── clean_data.py     # Cleans the raw CSV and outputs healthcare_clean.csv
    ├── load_data.py      # Loads the cleaned CSV into PostgreSQL
    └── queries.py        # Five ready-to-run query functions
```

---

## Setup

### Step 1 — Install PostgreSQL

**Mac:**
1. Download the installer from https://www.postgresql.org/download/macosx/
2. Run the installer and follow the prompts
3. When asked to set a password, write it down — you will need it later
4. Open a new terminal and run `psql --version` to confirm it installed correctly

**Windows:**
1. Download the installer from https://www.postgresql.org/download/windows/
2. Run the installer and follow the prompts
3. When asked to set a password, write it down — you will need it later
4. Open a new Command Prompt and run `psql --version` to confirm it installed correctly

---

### Step 2 — Create the Database

Open a terminal and run:

```bash
psql -U postgres
```

Enter your password when prompted. Then inside psql run:

```sql
CREATE DATABASE healthcare_db;
\q
```

---

### Step 3 — Clone or Download This Project

If you have git:
```bash
git clone <your-repo-url>
cd healthcare-db-practice
```

Or download the ZIP and unzip it, then open a terminal inside the folder.

---

### Step 4 — Set Up Your .env File

Copy the example file and fill in your credentials:

**Mac/Linux:**
```bash
cp .env.example .env
```

**Windows:**
```bash
copy .env.example .env
```

Open `.env` in any text editor and replace `your_password_here` with the PostgreSQL password you set during installation.

---

### Step 5 — Install Python Dependencies

Make sure you have Python 3 installed, then run:

```bash
pip install -r requirements.txt
```

---

### Step 6 — Create the Table

Run the SQL script to create the `patients` table inside your database:

**Mac/Linux:**
```bash
psql -U postgres -d healthcare_db -f schema/init.sql
```

**Windows:**
```bash
psql -U postgres -d healthcare_db -f schema/init.sql
```

---

## Running the Scripts

Run these three scripts in order from inside the `src/` folder:

```bash
cd src
```

**1. Clean the data:**
```bash
python clean_data.py
```
This reads `healthcare_dataset.csv` and produces `healthcare_clean.csv`.

**2. Load the data:**
```bash
python load_data.py
```
This inserts all rows from `healthcare_clean.csv` into the `patients` table.

**3. Run the queries:**
```bash
python queries.py
```
This runs all five query functions and prints the results to the terminal.

---

## Connecting Beekeeper Studio

Beekeeper Studio is a free GUI tool for browsing and querying your database visually.

1. Download it from https://www.beekeeperstudio.io/
2. Open Beekeeper Studio and click **New Connection**
3. Set the connection type to **PostgreSQL**
4. Fill in the fields:
   - Host: `localhost`
   - Port: `5432`
   - Database: `healthcare_db`
   - Username: `postgres`
   - Password: the password you set during PostgreSQL installation
5. Click **Test** to confirm it works, then click **Connect**

You can now browse the `patients` table and write SQL queries directly in the editor.

---

## Example Queries to Try in Beekeeper

**All patients admitted with Diabetes:**
```sql
SELECT name, age, doctor, hospital
FROM patients
WHERE LOWER(medical_condition) = 'diabetes';
```

**Average billing per insurance provider:**
```sql
SELECT insurance_provider, ROUND(AVG(billing_amount), 2) AS avg_billing
FROM patients
GROUP BY insurance_provider
ORDER BY avg_billing DESC;
```

**Number of admissions per month:**
```sql
SELECT
    EXTRACT(YEAR FROM date_of_admission) AS year,
    EXTRACT(MONTH FROM date_of_admission) AS month,
    COUNT(*) AS total_admissions
FROM patients
GROUP BY year, month
ORDER BY year, month;
```

**Patients with abnormal test results:**
```sql
SELECT name, age, medical_condition, doctor
FROM patients
WHERE LOWER(test_results) = 'abnormal';
```

**Top 10 doctors by patient count:**
```sql
SELECT doctor, COUNT(*) AS patient_count
FROM patients
GROUP BY doctor
ORDER BY patient_count DESC
LIMIT 10;
```
