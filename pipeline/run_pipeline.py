from pipeline.extract.extract_books import extract_books
from pipeline.transform.transform_books import transform_books
from pipeline.validation.validate_books import validate_books
from pipeline.load.load_books import load_books

def run_pipeline():

    print("Starting pipeline...")

    headers, books = extract_books()
    print(f"Extracted {len(books)} books.")

    df = transform_books(headers, books)
    print("Transformation completed.")

    if validate_books(df):
        load_books(df)
    else:
        print("Pipeline stopped due to validation errors.")


if __name__ == "__main__":
    run_pipeline()