import sqlite3
import pandas as pd

def query_sales_db(query: str):
    conn = sqlite3.connect("data/sales.db")
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def write_report(content: str):
    with open("reports/output.md", "w") as f:
        f.write(content)
    return "Report written"
