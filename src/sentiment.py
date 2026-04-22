from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def analyze_sentiment(text_list):
    results = sentiment_pipeline(text_list)
    return [res['label'] for res in results]