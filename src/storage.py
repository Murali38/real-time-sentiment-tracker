import os

def save_data(df):
    file_path = "../data/sentiment_data.csv"

    df.drop_duplicates(subset=["headline"], inplace=True)

    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', header=False, index=False)
    else:
        df.to_csv(file_path, index=False)

    print("Data saved successfully!")