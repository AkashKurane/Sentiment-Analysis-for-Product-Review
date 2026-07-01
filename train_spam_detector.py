import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

if __name__ == "__main__":
    data_path = os.path.join('spam_data', 'labeled_reviews.csv')
    df = pd.read_csv(data_path)
    
    # vectorize to convert text into numbers
    vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
    X = vectorizer.fit_transform(df['review_text'])
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Accuracy: {accuracy * 100:.2f}%")
    
    # Saving the trained model and vectorizer
    joblib.dump(model, 'spam_detector_model.joblib')
    joblib.dump(vectorizer, 'tfidf_vectorizer.joblib')
    print("✅ Model and vectorizer have been saved successfully.")