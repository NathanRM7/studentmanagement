import psycopg2
from psycopg2 import sql
from typing import List
from contextlib import contextmanager

# # PostgreSQL Database Connection Parameters
# DB_HOST = "localhost"
# DB_PORT = "5432"
# DB_NAME = "postgres"
# DB_USER = "postgres"
# DB_PASSWORD = "pass@123"
DB_HOST = "metro.proxy.rlwy.net"
DB_PORT = "57873"
DB_NAME = "railway"
DB_USER = "postgres"
DB_PASSWORD = "QbzCzKwnkvKjHjFfHwTuxUffNLjLtnjt"

# Establishing connection with the database
@contextmanager
def get_db_connection():
    conn = psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT
    )
    try:
        yield conn
    finally:
        conn.close()

# Function to insert student records into the database
def insert_student_records(records: List[dict]):
    query = """
    INSERT INTO public.students (
        uidno, sl_no, regno, fm_nm_en, dob, course, code, subj, q_no, dated, session,
        room, desk, c_code, c_name, repo, dummy, strength, slno
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.executemany(query, records)  # Bulk insert
        conn.commit()
        cursor.close()
def get_existing_regnos_uidnos(regnos_set: set):
    if not regnos_set:
        return set()
    
    # Convert set to a tuple for SQL IN clause
    regnos_tuple = tuple(regnos_set)
    print(regnos_tuple)
    with get_db_connection() as conn:
        cursor = conn.cursor()
        # Prepare query with placeholders
        query = """
            SELECT regno FROM students WHERE regno IN %s
        """
        
        cursor.execute(query, (regnos_tuple,))
        rows = cursor.fetchall()
        print(rows)
        # Clean up connection
        cursor.close()
        conn.close()
    
    # Extract existing uidnos
        existing = {row[0] for row in rows}
        print(existing)
        return existing