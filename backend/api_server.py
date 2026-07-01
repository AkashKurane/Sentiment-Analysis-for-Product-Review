from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
import pandas as pd
import joblib
import os
from io import BytesIO
from wordcloud import WordCloud
from sentiment_analysis import get_vader_sentiment
from keyword_extractor import extract_top_keywords

# ==========================================
# Flask Setup
# ==========================================
app = Flask(__name__)
CORS(app)

# Global dataframe to store uploaded data
df = pd.DataFrame()

# ==========================================
# ROUTE 1: Root Route
# ==========================================
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "✅ Sentiment Analysis API is running"}), 200


# ==========================================
# ROUTE 2: Upload Dataset
# ==========================================
@app.route("/upload", methods=["POST"])
def upload_file():
    global df

    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    filename = file.filename
    try:
        if filename.endswith(".csv"):
            df = pd.read_csv(file)
        elif filename.endswith((".xls", ".xlsx")):
            df = pd.read_excel(file)
        else:
            return jsonify({"error": "Unsupported file type"}), 400
    except Exception as e:
        return jsonify({"error": f"Error reading file: {str(e)}"}), 400

    # Ensure there is a 'review' column
    if "review" not in df.columns:
        possible_cols = [c for c in df.columns if "text" in c.lower() or "comment" in c.lower()]
        if possible_cols:
            df.rename(columns={possible_cols[0]: "review"}, inplace=True)
        else:
            return jsonify({"error": "No 'review' column found"}), 400

    # Clean and analyze
    df["Review"] = df["review"].astype(str)
    df["Sentiment"] = df["Review"].apply(get_vader_sentiment)

    # Count Sentiments
    sentiment_counts = df["Sentiment"].value_counts().to_dict()

    # Extract keyword summaries (remove 'br' words)
    def clean_keywords(keywords):
        return [(w, f) for w, f in keywords if w.lower() != "br"][:15]

    positive_text = " ".join(df[df["Sentiment"] == "Positive"]["Review"])
    neutral_text = " ".join(df[df["Sentiment"] == "Neutral"]["Review"])
    negative_text = " ".join(df[df["Sentiment"] == "Negative"]["Review"])

    top_positive = clean_keywords(extract_top_keywords(positive_text))
    top_neutral = clean_keywords(extract_top_keywords(neutral_text))
    top_negative = clean_keywords(extract_top_keywords(negative_text))

    # Generate overall WordCloud
    all_text = " ".join(df["Review"])
    os.makedirs("backend/static", exist_ok=True)
    wc = WordCloud(width=800, height=400, background_color="white").generate(all_text)
    wc.to_file("backend/static/wordcloud.png")

    return jsonify({
        "total": len(df),
        "positive": sentiment_counts.get("Positive", 0),
        "neutral": sentiment_counts.get("Neutral", 0),
        "negative": sentiment_counts.get("Negative", 0),
        "top_positive": top_positive,
        "top_neutral": top_neutral,
        "top_negative": top_negative
    })


# ==========================================
# ROUTE 3: Return Sample Reviews
# ==========================================
@app.route("/sample/<sentiment>")
def get_samples(sentiment):
    global df
    if df.empty:
        return jsonify({"samples": []})

    sentiment = sentiment.capitalize()
    if sentiment not in ["Positive", "Neutral", "Negative"]:
        return jsonify({"error": "Invalid sentiment"}), 400

    sample = df[df["Sentiment"] == sentiment]["Review"].head(10).tolist()
    return jsonify({"samples": sample})


# ==========================================
# ROUTE 4: WordCloud by Sentiment
# ==========================================
@app.route("/wordcloud/<sentiment>")
def get_sentiment_wordcloud(sentiment):
    global df
    if df.empty:
        return jsonify({"error": "No data uploaded"}), 400

    sentiment = sentiment.capitalize()
    if sentiment not in ["Positive", "Neutral", "Negative"]:
        return jsonify({"error": "Invalid sentiment"}), 400

    text = " ".join(df[df["Sentiment"] == sentiment]["Review"])
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    buffer = BytesIO()
    wc.to_image().save(buffer, "PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype="image/png")


# ==========================================
# ROUTE 5: Insights (for sentiment_detail.html)
# ==========================================
@app.route("/insights")
def sentiment_insights():
    global df
    if df.empty:
        return jsonify({"error": "No data uploaded"}), 400

    positive_text = " ".join(df[df["Sentiment"] == "Positive"]["Review"])
    neutral_text = " ".join(df[df["Sentiment"] == "Neutral"]["Review"])
    negative_text = " ".join(df[df["Sentiment"] == "Negative"]["Review"])

    def clean_keywords(keywords):
        return [(w, f) for w, f in keywords if w.lower() != "br"][:15]

    insights = {
        "top_positive": clean_keywords(extract_top_keywords(positive_text)),
        "top_neutral": clean_keywords(extract_top_keywords(neutral_text)),
        "top_negative": clean_keywords(extract_top_keywords(negative_text)),
        "samples_positive": df[df["Sentiment"] == "Positive"]["Review"].head(10).tolist(),
        "samples_neutral": df[df["Sentiment"] == "Neutral"]["Review"].head(10).tolist(),
        "samples_negative": df[df["Sentiment"] == "Negative"]["Review"].head(10).tolist()
    }

    return jsonify(insights)


# ==========================================
# ROUTE 6: Return Overall WordCloud
# ==========================================
@app.route("/wordcloud")
def overall_wordcloud():
    path = os.path.join("backend", "static", "wordcloud.png")
    if not os.path.exists(path):
        return jsonify({"error": "WordCloud not found"}), 404
    return send_from_directory("static", "wordcloud.png")


# ==========================================
# MAIN ENTRY POINT
# ==========================================
if __name__ == "__main__":
    os.makedirs("backend/static", exist_ok=True)
    app.run(port=8000, debug=True)
