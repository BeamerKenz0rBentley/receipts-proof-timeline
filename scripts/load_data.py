#TODO: separate database build/create from data load?
import os
import duckdb
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

root = Path(__file__).resolve().parents[1]
db_path = root / os.getenv("DB_PATH")
sql_dir = root / "sql"

conn = duckdb.connect(str(db_path))

#TODO: I don't love how this is set up. Create if exists will never allow for the evolution of a table schema the way its built now. Need to find a way to handle that because deleting the db and reloading everything is sorta not my ideal solution
#idea on the above for individual numbered files handling the evolution/alter table (add column if not exists) statements but i sorta hate that too
#I used an extension called db_project with steve for azure, maybe something like that exists?
#documentation allows union_by_name for csv/parquet
#best option is delta lake using parquet which would alloow built in schema evolution
#OR!!!!!! drop table then create table from parquet... but that happens every time so idk pls kill me

try:
    for fname in ["01_schema.sql", "02_seeds.sql","03_loads.sql"]:
        conn.execute((sql_dir / fname).read_text())
        print(f"Loaded data from: {fname}")
finally:
    print(f"Loaded data to db")