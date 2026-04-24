import pandas as pd

def extract_data(file_path='data/movie_metadata.csv'):
    """
    Extract data from CSV file
    """
    df = pd.read_csv(file_path)
    print(f"Data extracted successfully from {file_path}")
    return df