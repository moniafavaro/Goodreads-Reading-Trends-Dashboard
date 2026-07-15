from sqlalchemy import text
from database.connection import get_connection

with get_connection() as connection:
    result = connection.execute(text("SELECT version();"))
    print(result.fetchone())