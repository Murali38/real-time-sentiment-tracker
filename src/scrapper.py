import requests
from bs4 import BeautifulSoup
import pandas as pd

def fetch_headlines():
    url = "https://news.google.com/search?q=stock%20market"
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for item in soup.find_all("a"):
        text = item.text.strip()
        if text != "":
            headlines.append(text)

    headlines = list(set(headlines))

    df = pd.DataFrame(headlines, columns=["headline"])
    df = df[df["headline"].str.len() > 20]

    return df


if __name__ == "__main__":
    df = fetch_headlines()
    print(df.head())


from scrapper import fetch_headlines
from sentiment import analyze_sentiment

df = fetch_headlines()

# Apply sentiment
df['sentiment'] = analyze_sentiment(df['headline'].tolist())

print(df.head())