from pathlib import Path
from sqlalchemy import text
from database.connection import engine

schema_path = Path(__file__).parent / "schema.sql"

with open(schema_path, "r") as file:
    schema = file.read()

with engine.connect() as connection:
    for statement in schema.split(";"):
        if statement.strip():
            connection.execute(text(statement))

    connection.commit()

print("Database schema created successfully.")