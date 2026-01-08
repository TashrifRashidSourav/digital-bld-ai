
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def debug_sql_results():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor(dictionary=True)
        
        # This is the query from the logs (Line 21)
        sql = """
        (SELECT id, case_no, division, 'BLD' AS source FROM ocr_extractions WHERE (parties LIKE '%election%' OR subject LIKE '%election%' OR key_words LIKE '%election%' OR judgment LIKE '%election%' OR parties LIKE '%national%' OR subject LIKE '%national%' OR key_words LIKE '%national%' OR judgment LIKE '%national%') AND division NOT LIKE '%SCOB%' AND deleted_at IS NULL LIMIT 5) UNION (SELECT id, case_no, division, 'SCOB' AS source FROM ocr_extractions WHERE (parties LIKE '%election%' OR subject LIKE '%election%' OR key_words LIKE '%election%' OR judgment LIKE '%election%' OR parties LIKE '%national%' OR subject LIKE '%national%' OR key_words LIKE '%national%' OR judgment LIKE '%national%') AND division LIKE '%SCOB%' AND deleted_at IS NULL LIMIT 5)
        """
        
        print("Executing Logged SQL Query...")
        cursor.execute(sql)
        results = cursor.fetchall()
        
        bld_count = 0
        scob_count = 0
        
        print(f"Total Results: {len(results)}")
        for r in results:
            src = r.get('source', 'UNKNOWN')
            div = r.get('division', 'UNKNOWN')
            print(f"- {r['case_no']} | Div: {div} | Source: {src}")
            
            if src == 'BLD' or (div and 'SCOB' not in div):
                bld_count += 1
            if src == 'SCOB' or (div and 'SCOB' in div):
                scob_count += 1
                
        print(f"Summary: BLD={bld_count}, SCOB={scob_count}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    debug_sql_results()
