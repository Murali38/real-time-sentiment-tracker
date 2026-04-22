import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("../data/sentiment_data.csv")

st.title("📊 Real-Time Sentiment Dashboard")

# Show raw data
st.subheader("Raw Data")
st.dataframe(df.head())

# -------------------------------
# Sentiment Distribution
# -------------------------------
st.subheader("Sentiment Distribution")
sentiment_counts = df['sentiment'].value_counts()
st.bar_chart(sentiment_counts)

# -------------------------------
# Convert date column
# -------------------------------
df['date'] = pd.to_datetime(df['date'])

# -------------------------------
# Daily Sentiment Trend
# -------------------------------
st.subheader("Daily Sentiment Trend")

trend = df.groupby(['date', 'sentiment']).size().unstack().fillna(0)

st.line_chart(trend)

# -------------------------------
# Filter by date
# -------------------------------
st.subheader("Filter by Date")

available_dates = df['date'].dt.date.unique()

selected_date = st.selectbox("Select date", available_dates)

filtered_df = df[df['date'].dt.date == selected_date]

st.write(filtered_df)