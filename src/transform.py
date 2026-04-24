import pandas as pd

def transform_data(df):
    """
    Clean and transform IMDb dataset
    """

    # Select relevant columns
    df = df[['movie_title', 'genres', 'budget', 'gross', 'imdb_score']]

    # Rename columns
    df = df.rename(columns={
        'movie_title': 'title',
        'genres': 'genre'
    })

    # Drop missing values
    df = df.dropna()

    # Convert to numeric
    df['budget'] = pd.to_numeric(df['budget'], errors='coerce')
    df['gross'] = pd.to_numeric(df['gross'], errors='coerce')
    df['imdb_score'] = pd.to_numeric(df['imdb_score'], errors='coerce')

    # Remove invalid rows
    df = df.dropna(subset=['budget', 'gross'])

    # Feature engineering
    df['profit'] = df['gross'] - df['budget']
    df['rating_category'] = df['imdb_score'].apply(
        lambda x: 'High' if x >= 7 else 'Low'
    )

    # Clean title column
    df['title'] = df['title'].str.strip()

    print("Data transformed successfully")
    return df