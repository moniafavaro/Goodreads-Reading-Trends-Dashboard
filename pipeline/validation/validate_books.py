def validate_books(df):
    errors = []

    # Check primary key
    if df["book_id"].isnull().any():
        errors.append("Missing book_id values")

    if df["book_id"].duplicated().any():
        errors.append("Duplicate book_id values")

    # Check required fields
    if df["title"].isnull().any():
        errors.append("Missing title values")

    # Check ratings range
    invalid_ratings = df[
        (df["average_rating"] < 0) |
        (df["average_rating"] > 5)
    ]

    if len(invalid_ratings) > 0:
        errors.append(
            f"Invalid ratings found: {len(invalid_ratings)}"
        )

    # Final result
    if errors:
        print("Validation failed:")
        for error in errors:
            print("-", error)

        return False

    print("Validation passed.")
    return True