
import pandas as pd
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


books = pd.read_csv("GoodReads_100k_books.csv", on_bad_lines='skip')

books = books[["title", "author", "genre", "desc"]]

# Remove rows without a title fill missing text fields.
books.dropna(subset=["title"], inplace=True)
books["genre"] = books["genre"].fillna("")
books["desc"] = books["desc"].fillna("")
books["title"] = books["title"]
books["author"] = books["author"]

# Combine author, genre and description into one content field.
books["tags"] = (books["author"] + " " + books["genre"] + " " + books["desc"])

new_df = books[["title", "tags"]]
new_df["tags"] = new_df["tags"].str.lower().str.strip()

# Apply Porter stemming, following the notebook.
stemmer = PorterStemmer()

def stem(text):
    return " ".join(stemmer.stem(word) for word in text.split())

new_df["tags"] = new_df["tags"].apply(stem)
new_df.reset_index(drop=True, inplace=True)

# Convert book content to TF-IDF vectors.
tfidf = TfidfVectorizer(max_features=5000, stop_words="english")
vectors = tfidf.fit_transform(new_df["tags"])


def recommend(book):

    book_index = new_df[new_df["title"] == book].index[0]

    distance = cosine_similarity(vectors[book_index],vectors).flatten()

    books_list = sorted(list(enumerate(distance)),reverse=True, key=lambda x: x[1])[1:6]

    recommended_books = []

    for i in books_list:
        recommended_books.append(new_df.iloc[i[0]].title)

    return recommended_books
