import pandas as pd


def transform_books(headers, books):
    df = pd.DataFrame(books, columns=headers)

    # Remove accidental whitespace from column names
    df.columns = df.columns.str.strip()

    # Rename columns to match database schema
    df = df.rename(
        columns={
            "bookID": "book_id"
        }
    )

    # Convert numeric columns
    df["book_id"] = pd.to_numeric(df["book_id"], errors="coerce")
    df["average_rating"] = pd.to_numeric(
        df["average_rating"],
        errors="coerce"
    )

    df["num_pages"] = pd.to_numeric(
        df["num_pages"],
        errors="coerce"
    )

    df["ratings_count"] = pd.to_numeric(
        df["ratings_count"],
        errors="coerce"
    )

    df["text_reviews_count"] = pd.to_numeric(
        df["text_reviews_count"],
        errors="coerce"
    )

    # Convert dates
    df["publication_date"] = pd.to_datetime(
        df["publication_date"],
        errors="coerce"
    )

    # Clean text fields
    text_columns = [
        "title",
        "authors",
        "isbn",
        "isbn13",
        "language_code",
        "publisher"
    ]

    for column in text_columns:
        df[column] = df[column].str.strip()

    return df