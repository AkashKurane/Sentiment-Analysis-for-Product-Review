import pandas as pd
import os

def load_reviews(file_path):
    """Loads and cleans reviews from a CSV file into a pandas DataFrame."""
    try:
        df = pd.read_csv(file_path, usecols=['Text', 'Summary'])
        
        df.rename(columns={'Text': 'product_title', 'Summary': 'body'}, inplace=True)
        
        df.dropna(subset=['body'], inplace=True)
        return df
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return None

