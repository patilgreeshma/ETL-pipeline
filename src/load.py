from sqlalchemy import create_engine

def load_data(df):
    """
    Load data into SQLite database
    """
    engine = create_engine("sqlite:///imdb_movies.db")

    df.to_sql(
        name="movies_cleaned",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded into database successfully")