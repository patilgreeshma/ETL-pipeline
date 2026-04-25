# IMDb Movie Data Pipeline

A robust ETL (Extract, Transform, Load) pipeline designed to process movie metadata, perform data cleaning and feature engineering, and store the results in a SQLite database for further analysis.

## 🚀 Features

- **Automated Extraction**: Reads movie metadata directly from CSV files.
- **Data Cleaning**: Handles missing values and ensures correct data types for budgets, gross earnings, and scores.
- **Feature Engineering**: Calculates `profit` and categorizes movies into `rating_category` (High/Low) based on IMDb scores.
- **Database Storage**: Seamlessly loads processed data into a SQLite database (`imdb_movies.db`) using SQLAlchemy.
- **SQL Analysis**: Includes SQL scripts for querying the processed data.

## 🏗️ Project Structure

```text
movie-data-pipeline/
├── data/               # Source data files (CSV)
├── sql/                # SQL scripts for analysis
├── src/                # ETL source code
│   ├── extract.py      # Data extraction logic
│   ├── transform.py    # Data cleaning and transformation
│   └── load.py         # Database loading logic
├── main.py             # Pipeline entry point
├── requirements.txt    # Python dependencies
└── .gitignore          # Git ignore rules
```

## 🛠️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/patilgreeshma/ETL-pipeline.git
   cd movie-data-pipeline
   ```

2. **Set up a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Usage

Run the complete pipeline from the root directory:

```bash
python main.py
```

This will:
1. Extract data from `data/movie_metadata.csv`
2. Transform the data (clean titles, calculate profit, etc.)
3. Load the final dataset into `imdb_movies.db`

## 📊 Analytics

Once the pipeline has run, you can analyze the data using the provided SQL scripts:

```bash
sqlite3 imdb_movies.db < sql/analysis.sql
```
