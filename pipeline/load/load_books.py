from database.connection import engine

def load_books(df):
    df.to_sql(
        "books",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} books into database.")