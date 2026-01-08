
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def check_scob_election():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor(dictionary=True)
        
        print("Checking for SCOB cases with 'election'...")
        
        # Search Judgment
        query = """
            SELECT id, case_no, parties, division 
            FROM ocr_extractions 
            WHERE division LIKE '%SCOB%' 
            AND (subject LIKE '%election%' OR key_words LIKE '%election%' OR judgment LIKE '%election%')
            LIMIT 5
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        print(f"Found {len(results)} matches in SCOB:")
        for r in results:
            print(f"- {r['case_no']} | {r['division']}")
            
        if len(results) == 0:
            print("No SCOB cases found for 'election'. Check if data exists or keywords are different.")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    check_scob_election()
