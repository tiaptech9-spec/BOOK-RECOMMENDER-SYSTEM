
import pandas as pd
from sqlalchemy import create_engine, Text
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

print("Connected to Neon!")

total_rows = 0
first_chunk = True

for chunk in pd.read_csv(
    "GoodReads_100k_books.csv",
    usecols=["title", "author", "genre", "desc"],
    dtype=str,
    keep_default_na=False,
    on_bad_lines="skip",
    chunksize=2000
):

    chunk.dropna(subset=["title"], inplace=True)

    chunk["author"] = chunk["author"].fillna("")
    chunk["genre"] = chunk["genre"].fillna("")
    chunk["desc"] = chunk["desc"].fillna("")

    chunk.to_sql(
        "books",
        engine,
        if_exists="replace" if first_chunk else "append",
        index=False,
        dtype={
            "title": Text(),
            "author": Text(),
            "genre": Text(),
            "desc": Text()
        },
        method="multi",
        chunksize=500
    )

    first_chunk = False
    total_rows += len(chunk)

    print("Uploaded:", total_rows)

print("Upload completed!")
print("Total books:", total_rows)

engine.dispose()
