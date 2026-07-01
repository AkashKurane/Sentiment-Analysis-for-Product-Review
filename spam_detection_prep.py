import pandas as pd
import os

try:
    source_file = os.path.join('spam_data', 'deceptive_opinion_spam.csv')
    
    df = pd.read_csv(source_file)
    
    df.rename(columns={'text': 'review_text', 'deceptive': 'label'}, inplace=True)
    
    df['label'] = df['label'].replace({'truthful': 'real', 'deceptive': 'fake'})

    output_path = os.path.join('spam_data', 'labeled_reviews.csv')
    df.to_csv(output_path, index=False)
    
    print("✅ Dataset prepared successfully!")
    print(f"   Clean data saved to: '{output_path}'")

except FileNotFoundError:
    print(f"🔴 ERROR: The file was not found at '{source_file}'.")
    print("   Please make sure the 'deceptive_opinion_spam.csv' file is inside the 'spam_data' folder.")
except Exception as e:
    print(f"An error occurred: {e}")
    