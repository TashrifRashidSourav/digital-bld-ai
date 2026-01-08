import mysql.connector
from mysql.connector import Error
import sys

config = {
    'host': 'localhost',
    'port': 3306,
    'database': 'bldlegalized_bld',
    'user': 'root',
    'password': '',
    'charset': 'utf8mb4'
}

def check_table(table_name):
    try:
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor(dictionary=True)
        print(f"Checking {table_name}...", flush=True)
        cursor.execute(f"SELECT id, case_no, parties FROM {table_name} WHERE id = 13563")
        row = cursor.fetchone()
        if row:
            print(f"FOUND in {table_name}:", flush=True)
            print(f"  ID: {row['id']}", flush=True)
            print(f"  Case No: {row['case_no']}", flush=True)
            print(f"  Parties: {row['parties']}", flush=True)
            return True
        else:
            print(f"Not found in {table_name}", flush=True)
            return False
    except Error as e:
        print(f"Error checking {table_name}: {e}", flush=True)
    finally:
        if conn and conn.is_connected():
            conn.close()

found_ocr = check_table('ocr_extractions')
found_scob = check_table('scob_extractions')

