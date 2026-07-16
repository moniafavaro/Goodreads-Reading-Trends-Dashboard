from sqlalchemy import text
from database.connection import get_connection

with get_connection() as connection:
    version = connection.execute(text("SELECT version();")).fetchone()
    print(f"Connected: {version[0]}\n")

    print("Tables:")
    tables = connection.execute(
        text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public';
        """)
    )
    for table in tables:
        print(f"  - {table[0]}")

    count = connection.execute(text("SELECT COUNT(*) FROM books;")).fetchone()[0]
    print(f"\nBooks in database: {count}")