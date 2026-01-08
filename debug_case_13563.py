import mysql.connector
from mysql.connector import Error

config = {
    'host': 'localhost',
    'port': 3306,
    'database': 'bldlegalized_bld',
    'user': 'root',
    'password': '',
    'charset': 'utf8mb4'
}

try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, case_no, parties, judgment FROM ocr_extractions WHERE id = 13563")
    row = cursor.fetchone()
    if row:
        print(f"ID: {row['id']}")
        print(f"Case No: {row['case_no']}")
        print(f"Parties: {row['parties']}")
        # Safe snippet
        judg = row['judgment'] if row['judgment'] else ""
        print(f"Judgment Snippet: {judg[:100]}")
    else:
        print("Case 13563 not found in DB.")
except Error as e:
    print(f"Error: {e}")
finally:
    if conn and conn.is_connected():
        conn.close()
