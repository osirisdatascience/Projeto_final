import duckdb
from pathlib import Path

def load_rpa_data(df_rpa_lastnews_raw, df_rpa_economy_raw):
    dfs = [
        ("lastnews", df_rpa_lastnews_raw),
        ("economy", df_rpa_economy_raw)
    ]

    project_root = Path(__file__).resolve().parents[2]
    db_path = project_root / "data" / "processed" / "duckdb_rpa_database.duckdb"
    con = duckdb.connect(str(db_path))

    for name, df in dfs:
        table_name = f"{name}_rpa_data"
        con.register("df", df)
        con.execute(f"CREATE TABLE IF NOT EXISTS {table_name} AS SELECT * FROM df LIMIT 0")
        con.execute(f"INSERT INTO {table_name} SELECT * FROM df")

    con.close()
