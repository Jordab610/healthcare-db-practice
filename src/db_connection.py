"""
db_connection.py
Connects to the PostgreSQL database using credentials from the .env file.

How to use in another script:
    from db_connection import get_connection
    conn = get_connection()
"""

import os
import psycopg2
from dotenv import load_dotenv

# Reads the .env file and loads each line into the environment,
# so os.getenv() can access them below.
load_dotenv()


def get_connection():
    """
    Opens a connection to the PostgreSQL database and returns it.
    The calling script is responsible for closing the connection when done.
    """
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )
    return conn


# This block only runs if you execute this file directly (python db_connection.py).
# It won't run when another script imports this file.
if __name__ == "__main__":
    conn = get_connection()
    print("Connection successful!")
    conn.close()
