import os
import duckdb
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()

#get repo as root regardless of repo parent for other systems running script
#TODO: macs and windows work differently with backslashes, to set the default value do I need code to form the path to account for formatting differences?
#TODO: I could technically use code to add the path chosen to the env file for them for later - is doing something like that ever appropriate or beneficial though? In this case the env file is what would be used to change where the db lands not the other way around so doesn't make sense here but the concept stands if db_load.py needs to use an env variable... maybe something like this makes more sense in a readme file??

root = Path(__file__).resolve().parents[1]
env_db_path = os.getenv('DB_PATH', 'db/realhousewives.db')
db_path = root / env_db_path

db_path.parent.mkdir(parents=True, exist_ok=True)

conn = duckdb.connect(str(db_path))
conn.close()

print(f"Built DB at {db_path}")