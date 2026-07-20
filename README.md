# Goodreads Reading Trends Dashboard

A data pipeline and analysis project: raw Goodreads book data is extracted, cleaned, and loaded into a PostgreSQL database, then explored through a series of Jupyter notebooks covering exploratory data analysis, a machine learning prediction model, and a content-based book recommender.

## Project Overview

This project builds a full ETL pipeline for a Goodreads books dataset: raw CSV data is extracted, cleaned, validated, and loaded into a PostgreSQL database. From there, the data is analyzed across three notebooks — an exploratory analysis answering a set of business questions, a scikit-learn regression model testing whether a book's rating can be predicted from its features, and a nearest-neighbors book recommender enriched with genre data from an external API.

The goal was to practice a realistic, end-to-end analytics workflow — the data engineering steps (extraction, transformation, validation, loading) as well as the analysis that comes after.

## Data Sources

- **Goodreads Books dataset** (CSV), sourced from [Kaggle](https://www.kaggle.com/datasets/jealousleopard/goodreadsbooks), containing: `book_id`, `title`, `authors`, `average_rating`, `isbn`, `isbn13`, `language_code`, `num_pages`, `ratings_count`, `text_reviews_count`, `publication_date`, `publisher`.
- Raw data lives at `data/raw/goodreads_books.csv` (not committed — see `.gitignore`).
- The book recommender additionally enriches a sample of books with genre data from the [Open Library API](https://openlibrary.org/developers/api).

## Architecture

```
CSV (raw)
  → Extract   (pipeline/extract.py)
  → Transform (pipeline/transform.py)
  → Validate  (pipeline/validate.py)
  → Load      (pipeline/load.py)
  → PostgreSQL (database/)
  → Analysis (notebooks/)
      ├── exploratory_analysis.ipynb  — business questions & hypotheses
      ├── ml_model.ipynb              — rating prediction model
      └── recommender.ipynb           — book recommender (+ Open Library API)
```

## ETL Pipeline

The pipeline is orchestrated by `pipeline/run_pipeline.py` and runs in four stages:

1. **Extract** (`extract.py`) — reads the raw CSV and handles malformed rows where an author field contains an unescaped comma (merging the split columns back together). Rows that still don't match the expected column count are skipped and logged.
2. **Transform** (`transform.py`) — renames columns to match the database schema, converts numeric and date fields, and strips whitespace from text fields.
3. **Validate** (`validate.py`) — checks for missing/duplicate `book_id`s, missing titles, and out-of-range ratings before allowing the load to proceed.
4. **Load** (`load.py`) — writes the cleaned DataFrame into the `books` table via SQLAlchemy.

Run it with:

```bash
python -m pipeline.run_pipeline
```

## Database Design

A single `books` table (see `database/schema.sql`):

| Column | Type |
|---|---|
| book_id | INTEGER (PK) |
| title | TEXT |
| authors | TEXT |
| average_rating | NUMERIC(3,2) |
| isbn / isbn13 | VARCHAR |
| language_code | VARCHAR(10) |
| num_pages | INTEGER |
| ratings_count | INTEGER |
| text_reviews_count | INTEGER |
| publication_date | DATE |
| publisher | TEXT |

Schema is created with `database/create_tables.py`, and the connection is configured via a `.env` file (see Setup below).

## Analysis

Each notebook connects directly to PostgreSQL and reads the already-loaded `books` table — they don't re-run the pipeline or import from it. This is a deliberate two-layer split: the pipeline's validation (`pipeline/validate.py`) checks structural integrity before data is stored (missing/duplicate `book_id`s, missing titles, out-of-range ratings), while each notebook separately handles analysis-specific cleaning (e.g. dropping placeholder zero values) that only matters for that particular analysis, not for the data as stored.

### Exploratory Analysis (`notebooks/exploratory_analysis.ipynb`)

Answers five business questions using pandas:
- rating and review trends over time
- the most represented publishers/languages
- whether book length relates to rating
- which books/authors have the highest ratings-to-reviews engagement
- whether the most-reviewed books are also the highest-rated

Along the way, it works through a handful of real data-quality issues (placeholder zero values, small-sample-size noise in early publication years, box sets inflating page counts) that shape how the results should be read.

### Rating Prediction Model (`notebooks/ml_model.ipynb`)

Tests whether a book's average rating can be predicted from its page count, language, and publisher using a scikit-learn linear regression model.

### Book Recommender (`notebooks/recommender.ipynb`)

Since the dataset has no genre field, this notebook enriches a sample of best-rated books with genre tags from the Open Library API, then uses a nearest-neighbors model (page count, language, publisher, genre) to recommend similar books.

## Key Insights

- Average ratings have been stable (roughly 3.9–4.1) since the 1950s; earlier data is too sparse to draw conclusions from.
- Book length has no meaningful relationship with rating (correlation ≈ 0.17), and neither does popularity — books with more ratings or reviews aren't rated any higher (correlation ≈ 0.03–0.04). A rating-prediction model built on page count, language, and publisher performed poorly (R² ≈ 0.04), reinforcing that these features don't explain rating.
- English makes up about 95% of the dataset once regional variants (`en-US`, `en-GB`, `en-CA`) are combined with `eng`.
- The book recommender works well for series/franchise books, where publisher, genre, and length align tightly (e.g. recommending other *Calvin and Hobbes* collections or *Lord of the Rings* companion books) — but is noisier for standalone books, since metadata alone doesn't capture real thematic content.

## Technologies Used

- **Python** — pandas, SQLAlchemy, psycopg2, scikit-learn, requests
- **PostgreSQL** — data warehouse
- **Jupyter** — all analysis (EDA, ML, recommender)
- **Open Library API** — genre enrichment for the recommender
- **Claude (Anthropic)** — AI pair-programming assistant used throughout development

## Setup

1. Clone the repo and create a virtual environment: `python3 -m venv venv && source venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with `DATABASE_URL=postgresql://user:password@localhost:5432/goodreads_db`
4. Create the schema: `python -m database.create_tables`
5. (Optional) verify the connection and schema: `python -m database.verify`
6. Place the raw CSV at `data/raw/goodreads_books.csv`
7. Run the pipeline: `python -m pipeline.run_pipeline`
8. Explore the notebooks in `notebooks/` (Jupyter or VS Code)

## Future Improvements

- Tune the rating prediction model (e.g. try Ridge regression, compare parameters)
- Enrich the full dataset (rather than a 300-book sample) for the recommender, and try description-based similarity instead of just metadata
- Add unit tests for the transform/validation logic
- Containerize with Docker for easier setup
- Schedule the pipeline to run automatically (e.g. Airflow or a cron job)
