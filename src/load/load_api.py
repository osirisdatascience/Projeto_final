import duckdb
from pathlib import Path

def load_api_data(df):
    project_root = Path(__file__).resolve().parents[2]
    db_path = project_root / "data" / "processed" / "duckdb_api_database.duckdb"
    con = duckdb.connect(str(db_path))
    con.register("df", df)
    con.execute(f"CREATE TABLE IF NOT EXISTS currency_api_data AS SELECT * FROM df LIMIT 0")
    con.execute(f"INSERT INTO currency_api_data SELECT * FROM df")
    con.close()
