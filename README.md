# Book Recommendation System

A content-based book recommendation system built using Python, Streamlit, TF-IDF Vectorization, Porter Stemming, and Cosine Similarity. The application stores and retrieves book data from a Neon PostgreSQL database.

## Project Overview

This project recommends books based on their authors, genres, and descriptions. It uses Natural Language Processing (NLP) and machine learning techniques to find books that are similar to the selected book.

Book data is stored in a Neon PostgreSQL database, and the Streamlit application retrieves the data directly from the database.

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- NLTK
- SQLAlchemy
- PostgreSQL
- Neon Database
- TF-IDF Vectorization
- Porter Stemming
- Cosine Similarity

## Project Files

```text
book_recommender_project/
│
├── app.py
├── backend.py
├── neon.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
└── GoodReads_100k_books.csv
```

### File Description

- **app.py:** Streamlit application interface.
- **backend.py:** Handles book data processing and recommendation logic.
- **neon.py:** Uploads the original dataset to the Neon PostgreSQL database.
- **requirements.txt:** Contains the required Python libraries.
- **README.md:** Project documentation.
- **.gitignore:** Prevents sensitive and unnecessary files from being uploaded to GitHub.
- **.env:** Stores the Neon database connection string.
- **GoodReads_100k_books.csv:** Original dataset used for the initial database upload.

## Dataset

The project uses the GoodReads 100K Books dataset.

The dataset contains information such as:

- Book Title
- Author
- Genre
- Description
- Rating
- Reviews

For recommendations, the system uses four main columns:

- Title
- Author
- Genre
- Description

The original CSV dataset is only required for the initial upload to Neon. The application retrieves book data directly from the Neon database.

## Database Setup (Neon PostgreSQL)

This project uses Neon PostgreSQL as its cloud database.

### Steps to Connect Neon

1. Create an account on [Neon](https://neon.tech/).
2. Create a new PostgreSQL project.
3. Copy the database connection string.
4. Create a `.env` file in the project folder.
5. Add the connection string:

```env
DATABASE_URL="your_neon_database_connection_string"
```

**Important:** Never share your database connection string or upload your `.env` file to GitHub.

### Upload Dataset to Neon

Run the following command to upload the dataset:

```bash
python neon.py
```

The dataset will be stored in a PostgreSQL table named `books`.

This upload is required only once unless you want to upload the dataset again.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd BOOK-RECOMMENDATION-SYSTEM
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file and add your Neon database connection string:

```env
DATABASE_URL="your_neon_database_connection_string"
```

### 7. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## Recommendation System Workflow

1. Book data is retrieved from the Neon PostgreSQL database.
2. The system selects the title, author, genre, and description columns.
3. Missing values are handled.
4. Author, genre, and description are combined into a single tags column.
5. Text is converted to lowercase.
6. Porter Stemming reduces words to their root forms.
7. TF-IDF Vectorization converts text into numerical vectors.
8. Cosine Similarity calculates the similarity between books.
9. The system returns the five most similar books.

## Recommendation Algorithm

### TF-IDF Vectorization

TF-IDF (Term Frequency-Inverse Document Frequency) converts text into numerical values based on the importance of words.

### Porter Stemming

Porter Stemming reduces words to their root forms to improve text processing.

### Cosine Similarity

Cosine Similarity measures how similar two book vectors are. Books with higher similarity scores are considered more relevant.

## Features

- Content-based book recommendations.
- Neon PostgreSQL cloud database integration.
- Search and select books through Streamlit.
- NLP-based text processing.
- TF-IDF feature extraction.
- Cosine Similarity-based recommendations.
- Recommends five similar books.

## Security

The `.env` file contains sensitive database credentials and must not be uploaded to GitHub.

The `.gitignore` file excludes environment files and unnecessary Python files.

## Author

Book Recommendation System Project
