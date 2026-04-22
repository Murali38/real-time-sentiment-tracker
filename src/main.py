from scrapper import fetch_headlines
from sentiment import analyze_sentiment
from storage import save_data

df = fetch_headlines()

# Add sentiment
df['sentiment'] = analyze_sentiment(df['headline'].tolist())

# ✅ Add date HERE (important fix)
from datetime import datetime
df['date'] = datetime.now().date()

# Check columns
print(df.columns)

# Save
save_data(df)