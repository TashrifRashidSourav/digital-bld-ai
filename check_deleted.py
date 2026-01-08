
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def check_scob_deleted_status():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor(dictionary=True)
        
        print("Checking deleted_at status for SCOB 'election' cases...")
        
        # Search Judgment
        query = """
            SELECT id, case_no, division, deleted_at 
            FROM ocr_extractions 
            WHERE division LIKE '%SCOB%' 
            AND (subject LIKE '%election%' OR key_words LIKE '%election%' OR judgment LIKE '%election%')
            LIMIT 5
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        for r in results:
            status = "ACTIVE" if r['deleted_at'] is None else f"DELETED ({r['deleted_at']})"
            print(f"- {r['case_no']} | Status: {status}")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    check_scob_deleted_status()
