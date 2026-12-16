
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Load credentials from the .env file
load_dotenv()

# Create PostgreSQL connection
connection_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM public.transactions")
        )
        total = result.scalar_one()

        print("PostgreSQL connection successful!")
        print("Total transactions:", total)

except Exception as error:
    print("Database connection failed:")
    print(error)
