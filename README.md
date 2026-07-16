

Readme · MD
# Goodreads Reading Trends Dashboard
 
An end-to-end data pipeline and dashboard project that extracts, cleans, and loads Goodreads book data into a PostgreSQL database, then analyzes reading trends (ratings, publishers, page counts, publication dates) through Jupyter, Excel, and Tableau.
 
## Project Overview
 
This project builds a full ETL pipeline for a Goodreads books dataset: raw CSV data is extracted, cleaned and validated, and loaded into a PostgreSQL database. From there, the data is explored in a Jupyter notebook and Excel, with final findings presented in a Tableau dashboard.
 
The goal was to practice a realistic analytics workflow end-to-end — not just analysis in a notebook, but the data engineering steps (extraction, transformation, validation, loading) that come before it.
 
## Business Questions
 
> ⚠️ Draft — tighten these once your analysis is finalized.
 
- How have average ratings and review volume trended over time?
- Which publishers and languages are most represented, and how does that relate to average rating?
- Is there a relationship between book length (`num_pages`) and average rating or ratings count?
- Which books/authors have the highest ratings-to-reviews engagement?
## Data Sources
 
- **Goodreads Books dataset** (CSV), containing: `book_id`, `title`, `authors`, `average_rating`, `isbn`, `isbn13`, `language_code`, `num_pages`, `ratings_count`, `text_reviews_count`, `publication_date`, `publisher`.
- Raw data lives at `data/raw/goodreads_books.csv` (not committed — see `.gitignore`).
## Architecture
 
```
CSV (raw)
  → Extract  (pipeline/extract)
  → Transform (pipeline/transform)
  → Validate (pipeline/validation)
  → Load     (pipeline/load)
  → PostgreSQL (database/)
  → Analysis (notebooks/, excel/)
  → Dashboard (tableau/)
```
 
## ETL Pipeline
 
The pipeline is orchestrated by `pipeline/run_pipeline.py` and runs in four stages:
 
1. **Extract** (`extract_books.py`) — reads the raw CSV and handles malformed rows where an author field contains an unescaped comma (merging the split columns back together). Rows that still don't match the expected column count are skipped and logged.
2. **Transform** (`transform_books.py`) — renames columns to match the database schema, converts numeric and date fields, and strips whitespace from text fields.
3. **Validate** (`validate_books.py`) — checks for missing/duplicate `book_id`s, missing titles, and out-of-range ratings before allowing the load to proceed.
4. **Load** (`load_books.py`) — writes the cleaned DataFrame into the `books` table via SQLAlchemy.
Run it with:
 
```bash
python -m pipeline.run_pipeline
```
 
## Database Design
 
A single `books` table (see `database/schema.sql`):
 
| Column | Type | Notes |
|---|---|---|
| book_id | INTEGER (PK) | |
| title | TEXT | |
| authors | TEXT | |
| average_rating | NUMERIC(3,2) | |
| isbn / isbn13 | VARCHAR | |
| language_code | VARCHAR(10) | |
| num_pages | INTEGER | |
| ratings_count | INTEGER | |
| text_reviews_count | INTEGER | |
| publication_date | DATE | |
| publisher | TEXT | |
 
Schema is created with `database/create_tables.py`, and connection config is managed via `config/config.yaml` plus a `.env` file (see Setup below).
 
## Analysis
 
Exploratory analysis is done in `notebooks/exploratory_analysis.ipynb`, with a supporting pivot-table breakdown in `excel/analysis.xlsx`.
 
> ⚠️ TODO — fill in once the notebook/Excel analysis is complete.
 
## Dashboard
 
The final dashboard is built in Tableau (`tableau/dashboard.twbx`).
 
> ⚠️ TODO — add a screenshot to `images/dashboard_preview.png` and embed it here once the dashboard is built:
> `![Dashboard preview](images/dashboard_preview.png)`
 
## Key Insights
 
> ⚠️ TODO — summarize your top 3-5 findings here once analysis is complete. This section (along with a dashboard screenshot) is usually the first thing reviewers read, so it's worth writing last but polishing most.
 
## Technologies Used
 
- **Python** — pandas, SQLAlchemy, psycopg2
- **PostgreSQL** — data warehouse
- **Jupyter** — exploratory analysis
- **Excel** — pivot table analysis
- **Tableau** — final dashboard
## Setup
 
1. Clone the repo and install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file with `DATABASE_URL=postgresql://user:password@localhost:5432/goodreads_db`
3. Create the schema: `python database/create_tables.py`
4. Place the raw CSV at `data/raw/goodreads_books.csv`
5. Run the pipeline: `python -m pipeline.run_pipeline`
## Future Improvements
 
- Schedule the pipeline to run automatically (e.g. Airflow or a cron job)
- Add unit tests for the transform/validation logic
- Containerize with Docker for easier setup
- Expand validation rules (e.g. flag suspicious page counts or future publication dates)
 
