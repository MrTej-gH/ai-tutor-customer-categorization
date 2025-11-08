import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def search_similar(query, df, top_n=5):
    if "Description" not in df.columns:
        return pd.DataFrame()

    descriptions = df["Description"].astype(str).fillna("").tolist()
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(descriptions + [query])

    similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()
    top_indices = similarity.argsort()[-top_n:][::-1]

    return df.iloc[top_indices][["Description", "UnitPrice", "Quantity"]]
