
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def check_scob_data():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor()
        
        # Check Total Count
        cursor.execute("SELECT COUNT(*) FROM ocr_extractions")
        total = cursor.fetchone()[0]
        print(f"Total Cases: {total}")
        
        # Check SCOB Count (via Division)
        cursor.execute("SELECT COUNT(*) FROM ocr_extractions WHERE division LIKE '%SCOB%'")
        scob_div = cursor.fetchone()[0]
        print(f"Cases with division LIKE '%SCOB%': {scob_div}")
        
        # Check if 'SCOB' key exists in other columns?
        cursor.execute("SELECT COUNT(*) FROM ocr_extractions WHERE book_volume LIKE '%SCOB%' OR source LIKE '%SCOB%'")
        other_scob = cursor.fetchone()[0]
        print(f"Cases with SCOB in other fields: {other_scob}")
        
        # Sample SCOB Division
        if scob_div > 0:
            cursor.execute("SELECT id, case_no, division FROM ocr_extractions WHERE division LIKE '%SCOB%' LIMIT 3")
            print("Sample SCOB Cases:")
            for row in cursor.fetchall():
                print(row)
                
        # Check BLD Count (Inverse)
        print(f"Potential BLD Cases: {total - scob_div}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    check_scob_data()
