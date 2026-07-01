import streamlit as st
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from sklearn.feature_extraction.text import TfidfVectorizer

@st.cache_data
def fetch_data():
    """Connects to MySQL and fetches all reviews, including product titles."""
    try:
        db = mysql.connector.connect(
            host="127.0.0.1", user="root", password="",
            database="product_reviews_db", port=3307
        )
        query = "SELECT product_title, review_text, sentiment FROM reviews"
        df = pd.read_sql(query, con=db)
        return df
    finally:
        if 'db' in locals() and db.is_connected():
            db.close()

def extract_top_phrases(text_series, n=20):
    """Extracts top TF-IDF phrases (2-3 words) from a pandas Series of text."""
    if text_series.empty:
        return pd.DataFrame(columns=['phrase', 'score'])
        
    vectorizer = TfidfVectorizer(
        ngram_range=(2, 3), 
        stop_words='english',
        max_features=1000
    )
    tfidf_matrix = vectorizer.fit_transform(text_series)
    feature_names = vectorizer.get_feature_names_out()
    
    df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)
    phrase_scores = df_tfidf.sum().sort_values(ascending=False)
    
    return pd.DataFrame({'phrase': phrase_scores.index, 'score': phrase_scores.values}).head(n)

st.set_page_config(page_title="Product Review Sentiment Dashboard", layout="wide")
st.title(" Product Review Sentiment Analysis")
reviews_df = fetch_data()

st.sidebar.header("Dashboard Filters")
product_list = ["All Products"] + sorted(reviews_df['product_title'].unique().tolist())
selected_product = st.sidebar.selectbox("Select a Product", product_list)
keyword_search = st.sidebar.text_input("Search by Keyword")

if selected_product == "All Products":
    filtered_df = reviews_df
else:
    filtered_df = reviews_df[reviews_df['product_title'] == selected_product]

if keyword_search:
    filtered_df = filtered_df[filtered_df['review_text'].str.contains(keyword_search, case=False, na=False)]

if not filtered_df.empty:
    st.subheader(f"Displaying Results for: {selected_product}")
    if keyword_search:
        st.write(f"Filtered by keyword: '{keyword_search}'")
        
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    col1.metric("Total Reviews", f"{len(filtered_df)}")
    positive_reviews = filtered_df['sentiment'].value_counts().get('Positive', 0)
    col2.metric("Positive Reviews", f"{positive_reviews}")
    negative_reviews = filtered_df['sentiment'].value_counts().get('Negative', 0)
    col3.metric("Negative Reviews", f"{negative_reviews}")

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.subheader("Sentiment Distribution")
        sentiment_counts = filtered_df['sentiment'].value_counts()
        if not sentiment_counts.empty:
            fig1, ax1 = plt.subplots()
            ax1.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', startangle=90)
            ax1.axis('equal')
            st.pyplot(fig1)

    with chart_col2:
        st.subheader("Sentiment Counts")
        st.bar_chart(sentiment_counts)

    st.markdown("---")
    st.subheader("Word Clouds")
    
    positive_text = filtered_df[filtered_df['sentiment'] == 'Positive']['review_text']
    negative_text = filtered_df[filtered_df['sentiment'] == 'Negative']['review_text']
    
    wc_col1, wc_col2 = st.columns(2)
    with wc_col1:
        st.markdown("#### In Positive Reviews")
        if not positive_text.empty:
            long_text = ' '.join(positive_text)
            wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='Greens').generate(long_text)
            fig, ax = plt.subplots()
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)
        else:
            st.write("No positive reviews to display.")

    with wc_col2:
        st.markdown("#### In Negative Reviews")
        if not negative_text.empty:
            long_text = ' '.join(negative_text)
            wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='Reds').generate(long_text)
            fig, ax = plt.subplots()
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)
        else:
            # THIS MESSAGE IS THE NEW IMPROVEMENT
            st.write("No negative reviews to display.")

    st.markdown("---")
    st.subheader("Top Key Phrases")
    kw_col1, kw_col2 = st.columns(2)

    with kw_col1:
        st.markdown("#### In Positive Reviews")
        if not positive_text.empty:
            positive_phrases_df = extract_top_phrases(positive_text).head(10).sort_values(by="score", ascending=True)
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.barh(positive_phrases_df['phrase'], positive_phrases_df['score'], color='seagreen')
            ax.set_xlabel("Importance Score")
            ax.set_title("Top 10 Positive Phrases")
            st.pyplot(fig)

    with kw_col2:
        st.markdown("#### In Negative Reviews")
        if not negative_text.empty:
            negative_phrases_df = extract_top_phrases(negative_text).head(10).sort_values(by="score", ascending=True)
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.barh(negative_phrases_df['phrase'], negative_phrases_df['score'], color='crimson')
            ax.set_xlabel("Importance Score")
            ax.set_title("Top 10 Negative Phrases")
            st.pyplot(fig)
        else:
            st.write("No negative phrases to display.")


    st.markdown("---")
    st.subheader("Review Explorer")
    
    show_reviews = st.expander("Click here to see individual reviews based on your filters")
    with show_reviews:
        st.markdown("#### Latest Positive Reviews")
        st.dataframe(filtered_df[filtered_df['sentiment'] == 'Positive'][['product_title', 'review_text']].tail())
        
        st.markdown("#### Latest Negative Reviews")
        st.dataframe(filtered_df[filtered_df['sentiment'] == 'Negative'][['product_title', 'review_text']].tail())

else:
    st.warning("No data found for the selected filters. Please adjust your selection.")
    