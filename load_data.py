import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Load the CSV
df = pd.read_csv("shopping_trends.csv")

# Make column names Postgres-friendly
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Connection details (same as in pgAdmin)
user = "postgres"
password = quote_plus("1234")   # handles special characters
host = "localhost"
port = 5432
database = "shopping_trends"

engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}")

# Creates the table automatically and inserts all rows
df.to_sql("shopping_trends", engine, if_exists="replace", index=False)

print("Done:", len(df), "rows imported")