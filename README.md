# Book Recommendation System

A content-based book recommendation system built from the `books_recommender.ipynb` notebook using Streamlit, TF-IDF, Porter stemming and cosine similarity.

## Project files

```text
book_recommender_project/
├── app.py
├── backend.py
├── requirements.txt
├── README.md
└── GoodReads_100k_books.csv   # dataset (download separately)
```

## 1. Dataset

### Download Link

Download the dataset from Kaggle:
https://www.kaggle.com/datasets/mdhamani/goodreads-books-100k

The notebook uses **GoodReads_100k_books.csv**. Download the same dataset used in your notebook and place the CSV file in the project folder, beside `app.py` and `backend.py`.

The CSV must contain these columns:

- `title`
- `author`
- `genre`
- `desc`


## 2. Create and activate a virtual environment

### Windows PowerShell

```powershell
python -m venv web
web\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the commands below using the Python executable inside `.venv`, or adjust the execution policy for your user.

## 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Run the application

Make sure the terminal is opened in the project folder, then run:

```powershell
streamlit run app.py
```

Streamlit will show a local URL in the terminal. Open that URL in your browser.

## How it works

1. The dataset is loaded with pandas.
2. Rows without a title or author are removed; missing genre and description values are filled with empty text.
3. Author, genre and description are combined into a single `tags` field.
4. Text is converted to lowercase and whitespace is trimmed.
5. Porter stemming reduces words to their word stems.
6. `TfidfVectorizer` converts the text into numerical TF-IDF vectors (maximum 5,000 features; English stop words are removed).
7. Cosine similarity compares the selected book with the other books.
8. The app displays the five highest-ranked similar books, excluding the selected book itself.

## Notes

- This is a **content-based** recommender. It uses book metadata and descriptions, not user ratings or collaborative filtering.
- The notebook intentionally drops the `rating` column for this content based recommendation approach.
