
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def migrate_scob_data():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bldlegalized_bld"
        )
        cursor = conn.cursor(dictionary=True)
        
        print("Starting SCOB Migration...")
        
        # 1. Check if SCOB_extractions already exists
        cursor.execute("SHOW TABLES LIKE 'SCOB_extractions'")
        if cursor.fetchone():
            print("Table 'SCOB_extractions' already exists. Skipping creation.")
        else:
            print("Creating 'SCOB_extractions' table...")
            # Clone structure
            cursor.execute("CREATE TABLE SCOB_extractions LIKE ocr_extractions")
            conn.commit()
            print("Table created.")

        # 2. Count SCOB data in old table
        cursor.execute("SELECT COUNT(*) as count FROM ocr_extractions WHERE division LIKE '%SCOB%'")
        count_old = cursor.fetchone()['count']
        print(f"Found {count_old} SCOB cases in 'ocr_extractions'.")
        
        if count_old > 0:
            # 3. Copy Data
            print("Copying data to 'SCOB_extractions'...")
            cursor.execute("INSERT INTO SCOB_extractions SELECT * FROM ocr_extractions WHERE division LIKE '%SCOB%'")
            conn.commit()
            
            # 4. Verify Copy
            cursor.execute("SELECT COUNT(*) as count FROM SCOB_extractions")
            count_new = cursor.fetchone()['count']
            print(f"Verified {count_new} cases in 'SCOB_extractions'.")
            
            if count_new == count_old:
                # 5. Delete from old table
                print("Deleting moved data from 'ocr_extractions'...")
                cursor.execute("DELETE FROM ocr_extractions WHERE division LIKE '%SCOB%'")
                conn.commit()
                print("Deletion complete. Migration Successful.")
            else:
                print("ERROR: Row counts do not match! Aborting deletion.")
        else:
            print("No SCOB data found to migrate.")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    migrate_scob_data()
