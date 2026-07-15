from sqlalchemy import text
from connection import engine

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT COUNT(*) FROM books;")
    )

    count = result.fetchone()[0]

    print(f"Books in database: {count}")