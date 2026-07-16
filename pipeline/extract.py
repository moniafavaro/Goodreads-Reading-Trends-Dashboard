import csv
from pathlib import Path

def extract_books():
    file_path = Path(__file__).parents[1] / "data" / "raw" / "goodreads_books.csv"

    expected_columns = 12
    books = []

    with open(file_path, encoding="utf-8") as file:
        reader = csv.reader(file)
        headers = next(reader)

        for row_number, row in enumerate(reader, start=2):
            if len(row) == expected_columns:
                books.append(row)
            elif len(row) == expected_columns + 1:
                # Fix rows where author contains an unescaped comma
                fixed_row = [
                    row[0],
                    row[1],
                    row[2] + "," + row[3],
                    *row[4:]
                ]

                books.append(fixed_row)
            else:
                print(f"Skipping unexpected row {row_number}: {row}")

    return headers, books