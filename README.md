# 🎯 Product Review Sentiment Analysis & Spam Detection

A comprehensive, full-stack machine learning project designed to extract actionable insights from product reviews. This repository contains the tools to analyze sentiment, visualize key phrases, and automatically flag deceptive or spam reviews.

## 🚀 Features

* **RESTful API (Flask):** A backend server that handles CSV/Excel dataset uploads, processes text using VADER sentiment analysis, and generates dynamic insights like WordClouds and keyword summaries.
* **Dual Dashboards:** * **Streamlit App:** An interactive dashboard that connects directly to a MySQL database to filter reviews by product or keyword, displaying interactive charts, WordClouds, and TF-IDF key phrase extraction.
    * **Web Dashboard:** A clean HTML/CSS/JS frontend utilizing Chart.js for visualizing sentiment distribution and keyword frequencies directly from user-uploaded files.
* **Machine Learning Spam Detection:** An automated pipeline that trains a Random Forest Classifier using TF-IDF vectorization to identify and filter out deceptive reviews, achieving high accuracy on labeled datasets.

## 📂 Project Structure

* `app.py`: Streamlit dashboard for database-driven review analysis.
* `backend/api_server.py`: Flask application providing sentiment analysis endpoints and file upload capabilities.
* `train_spam_detector.py`: Scikit-learn script for training the spam detection model.
* `website/`: Frontend assets including HTML, CSS, and JS for the web-based review dashboard.

## 🛠️ Technologies Used

* **Backend & Data Processing:** Python, Flask, Pandas, MySQL Connector
* **Machine Learning & NLP:** Scikit-Learn (Random Forest, TF-IDF), VADER Sentiment, WordCloud
* **Frontend Data Visualization:** Streamlit, Matplotlib, Chart.js, HTML5/CSS3

## ⚙️ Setup & Installation

1. **Install Dependencies:**
   Ensure you have Python installed, then install the required libraries:
   ```bash
   pip install streamlit pandas mysql-connector-python matplotlib wordcloud scikit-learn flask flask-cors joblib
   ```
2. **Database Configuration:**
   The Streamlit app expects a MySQL database named `product_reviews_db` running on `localhost` port `3307`. Ensure your local database matches these credentials or update `app.py`.
3. **Train the Spam Detector:**
   Before predicting spam, run the training script to generate the `.joblib` model files:
   ```bash
   python train_spam_detector.py
   ```
4. **Run the Flask Backend:**
   Start the API server to handle file uploads and sentiment routing:
   ```bash
   python backend/api_server.py
   ```
5. **Run the Dashboards:**
   * For the Streamlit app: `streamlit run app.py`
   * For the Web Dashboard: Open `website/index.html` in your browser.

