from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

def run_pipeline():
    print("Starting ETL pipeline...")

    df = extract_data("data/movie_metadata.csv")
    df = transform_data(df)
    load_data(df)

    print("Pipeline executed successfully")

if __name__ == "__main__":
    run_pipeline()