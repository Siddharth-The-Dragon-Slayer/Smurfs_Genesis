import os
import psycopg2
from dotenv import load_dotenv

# Load from backend/.env specifically
load_dotenv("backend/.env")

DATABASE_URL = os.getenv("DATABASE_URL")

def verify():
    if not DATABASE_URL:
        print("❌ DATABASE_URL not found")
        return

    # Masking password for output
    try:
        from urllib.parse import urlparse
        parsed = urlparse(DATABASE_URL)
        masked_url = f"{parsed.scheme}://{parsed.username}:****@{parsed.hostname}{parsed.path}"
        print(f"Connecting to: {masked_url}")
    except:
        print(f"Connecting to: {DATABASE_URL}")

    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        
        # List all tables in the public schema
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        
        tables = cur.fetchall()
        print("\nTables found in 'public' schema:")
        if not tables:
            print("- No tables found.")
        for table in tables:
            print(f"- {table[0]}")
            
        cur.close()
        conn.close()
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    verify()
