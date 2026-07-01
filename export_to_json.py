import mysql.connector
import pandas as pd

# Connect to your MySQL database
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",
    database="product_reviews_db",
    port=3307
)

# Fetch reviews
df = pd.read_sql("SELECT * FROM reviews", con=db)
db.close()

# Save to JSON (in website folder)
df.to_json("website/data.json", orient="records", indent=4)

print("✅ Exported reviews to website/data.json successfully!")
