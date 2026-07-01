import pandas as pd
import os
import mysql.connector
import joblib

from load_data import load_reviews
from backend.sentiment_analysis import get_vader_sentiment

# Loading the saved spam detector model 
spam_model = joblib.load('spam_detector_model.joblib')
tfidf_vectorizer = joblib.load('tfidf_vectorizer.joblib')

def filter_spam_reviews(df):
    """Uses the loaded model to filter out fake reviews."""
    print("Predicting and filtering fake reviews")
    review_features = tfidf_vectorizer.transform(df['body'])
    df['spam_prediction'] = spam_model.predict(review_features)
    
    spam_count = df[df['spam_prediction'] == 'fake'].shape[0]
    print(f"Found and removed {spam_count} potential fake reviews.")
    
    authentic_reviews_df = df[df['spam_prediction'] == 'real'].copy()
    return authentic_reviews_df

def store_reviews_in_db(reviews_df):
    """Connects to the database, clears it, and inserts new data including product_id."""
    try:
        db = mysql.connector.connect(
            host="127.0.0.1", user="root", password="",
            database="product_reviews_db", port=3307
        )
        cursor = db.cursor()
        
        print("Clearing old data from the 'reviews' table...")
        cursor.execute("TRUNCATE TABLE reviews")
        
        print("Inserting authentic reviews into the database...")
        records_inserted = 0
        total_records = len(reviews_df)
        
        for index, row in reviews_df.iterrows():
            sql = "INSERT INTO reviews (product_id, product_title, review_text, sentiment) VALUES (%s, %s, %s, %s)"
            val = (int(row['product_id']), str(row['product_title']), str(row['body']), str(row['sentiment']))
            cursor.execute(sql, val)
            records_inserted += 1
            
            if records_inserted % 10000 == 0:
                print(f"   ... {records_inserted} / {total_records} records inserted ...")

        db.commit()
        print(f"\n Success! {records_inserted} authentic records were inserted.")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'db' in locals() and db.is_connected():
            db.close()

if __name__ == "__main__":
    df = load_reviews(os.path.join('data', 'Reviews.csv'))

    if df is not None:
        authentic_df = filter_spam_reviews(df)
        
        print("Analyzing sentiment with VADER model...")
        authentic_df['sentiment'] = authentic_df['body'].apply(get_vader_sentiment)

        print("Generating unique Product IDs...")
        authentic_df['product_id'] = authentic_df['product_title'].astype('category').cat.codes
        
        store_reviews_in_db(authentic_df)

        