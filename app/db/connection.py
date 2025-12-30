from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=False)

def execute_sql(sql: str):
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        # Fetch all rows as list of dict
        return [dict(row) for row in result]
