import pandas as pd
import sqlite3
from pathlib import Path


Path("../data/processed").mkdir(parents=True, exist_ok=True)
Path("../db").mkdir(parents=True, exist_ok=True)


conn = sqlite3.connect("../data/db/bluestock_mf.db")


files = {
    "nav_history": "../data/raw/nav_history.csv",
    "investor_transactions": "../data/raw/investor_transactions.csv",
    "scheme_performance": "../data/raw/scheme_performance.csv"
}

for table, file in files.items():

   
    df = pd.read_csv(file)

  
    df = df.drop_duplicates()
    df = df.dropna(how="all")

    if table == "nav_history":
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df = df.dropna(subset=["date", "nav"])
        df = df[df["nav"] > 0]

    elif table == "investor_transactions":
        df["transaction_date"] = pd.to_datetime(
            df["transaction_date"], errors="coerce"
        )
        df["amount_inr"] = pd.to_numeric(
            df["amount_inr"], errors="coerce"
        )
        df = df.dropna(subset=["transaction_date", "amount_inr"])
        df = df[df["amount_inr"] > 0]

 
    df.to_csv(f"../data/processed/{table}.csv", index=False)
    df.to_sql(table, conn, if_exists="replace", index=False)

    print(table, "ETL completed:", len(df), "records")

conn.close()


