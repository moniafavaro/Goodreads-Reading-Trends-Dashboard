from sqlalchemy import text
from connection import engine

with engine.connect() as connection:
    result = connection.execute(
        text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public';
        """)
    )

    for table in result:
        print(table[0])