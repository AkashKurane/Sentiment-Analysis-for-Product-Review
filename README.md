# 📊 Sentiment Analysis for Product Review

## Overview

Sentiment Analysis for Product Review is a Machine Learning and Natural Language Processing (NLP) based web application that analyzes customer reviews to determine their sentiment and identify spam or fake reviews. The project combines sentiment analysis, spam detection, keyword extraction, and interactive visualizations to help users better understand customer feedback. It includes a Streamlit dashboard, a Flask backend, and a web-based interface for data visualization. :contentReference[oaicite:0]{index=0}

---

## Features

- Analyze product reviews using Natural Language Processing
- Classify reviews as Positive, Neutral, or Negative using VADER
- Detect spam or fake reviews using a Random Forest Classifier
- Upload review datasets for analysis
- Generate Word Clouds from review text
- Extract important keywords using TF-IDF
- Visualize review insights through interactive charts
- Store and retrieve review data using MySQL
- Interactive dashboard built with Streamlit

---

## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Chart.js

### Backend
- Python
- Flask
- Streamlit

### Machine Learning & NLP
- Scikit-Learn
- Random Forest Classifier
- TF-IDF Vectorizer
- VADER Sentiment Analyzer
- Pandas
- NumPy
- WordCloud

### Database
- MySQL

---

## Project Structure

```
Sentiment-Analysis-for-Product-Review
│
├── backend/
├── website/
├── spam_data/
├── app.py
├── database_storage.py
├── export_to_json.py
├── load_data.py
├── spam_detection_prep.py
├── train_spam_detector.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Working

1. Load the product review dataset.
2. Clean and preprocess review text.
3. Convert text into numerical features using TF-IDF.
4. Detect spam reviews using the trained Random Forest model.
5. Perform sentiment analysis using the VADER sentiment analyzer.
6. Store and retrieve processed review data from MySQL.
7. Display results through the Streamlit dashboard and web interface with interactive charts and visualizations.

---

## Modules

- Review Data Processing
- Sentiment Analysis
- Spam Review Detection
- Keyword Extraction
- Word Cloud Generation
- Dashboard and Data Visualization
- Database Management

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/AkashKurane/Sentiment-Analysis-for-Product-Review.git
cd Sentiment-Analysis-for-Product-Review
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train the Spam Detection Model

```bash
python train_spam_detector.py
```

### Run the Application

```bash
streamlit run app.py
```

> **Note:** The application requires a configured MySQL database before running successfully.

---

## Output

The application provides:

- Product review sentiment classification
- Spam/Fake review detection
- Sentiment distribution
- Keyword extraction
- Word Cloud visualization
- Interactive charts and dashboards
- Customer feedback insights