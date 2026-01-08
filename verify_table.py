
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def list_tables():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor()
        
        print("Listing tables in 'bldlegalized_bld':")
        cursor.execute("SHOW TABLES")
        tables = [x[0] for x in cursor.fetchall()]

        print(f"All Tables: {tables}")
        
        if "SCOB_extractions" in tables or "scob_extractions" in tables:
            print("✅ SUCCESS: Table found (checking case variants)!")
        else:
            print("❌ FAILURE: 'SCOB_extractions' NOT found.")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    list_tables()
