import dotenv
import os
import psycopg

from extract import fetch_table_a
from psycopg.types.json import Jsonb

def save_table(conn, table):
    with conn.cursor() as cur:
        cur.execute("INSERT INTO raw.nbp_table_a(table_no, effective_date, payload) VALUES (%s, %s, %s) ON CONFLICT (table_no) DO NOTHING", (table["no"], table["effectiveDate"], Jsonb(table)))
        return cur.rowcount

dotenv.load_dotenv()
if __name__ == "__main__":
    table = fetch_table_a()
    with psycopg.connect(
        dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), 
        host=os.getenv("DB_HOST"), port=os.getenv("DB_PORT"), 
        password=os.getenv("DB_PASSWORD")
        ) as conn:
            is_saved = save_table(conn, table)
            if is_saved:
                print(f"Saved table {table["no"]}, [{table["effectiveDate"]}]")
            else:
                 print(f"Table {table["no"]}, [{table["effectiveDate"]}] already in database, skipped")