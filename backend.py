import pandas as pd
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Connect to Neon Database
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Fetch books from Neon
query = 'SELECT title, author, genre, "desc" FROM books'
books = pd.read_sql_query(query, engine)

# Select required columns
books = books[["title", "author", "genre", "desc"]]

# Remove rows without title
books.dropna(subset=["title"], inplace=True)

books["genre"] = books["genre"].fillna("")
books["desc"] = books["desc"].fillna("")
books["author"] = books["author"].fillna("")

# Combine content
books["tags"] = (books["author"] + " " + books["genre"] + " " +books["desc"])

new_df = books[["title", "tags"]].copy()
new_df["tags"] = new_df["tags"].str.lower().str.strip()

# Porter Stemming
stemmer = PorterStemmer()

def stem(text):
    return " ".join(stemmer.stem(word) for word in text.split())

new_df["tags"] = new_df["tags"].apply(stem)
new_df.reset_index(drop=True, inplace=True)

# TF-IDF
tfidf = TfidfVectorizer(max_features=5000,stop_words="english")

vectors = tfidf.fit_transform(new_df["tags"])

# Recommendation Function
def recommend(book):

    book_index = new_df[new_df["title"] == book].index[0]

    distance = cosine_similarity(
        vectors[book_index], vectors
    ).flatten()

    books_list = sorted( list(enumerate(distance)),reverse=True, key=lambda x: x[1])[1:6]

    recommended_books = []

    for i in books_list:
        recommended_books.append(new_df.iloc[i[0]].title)

    return recommended_books
