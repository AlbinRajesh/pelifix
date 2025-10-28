import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import LabelEncoder
from core.models import Movie 

from thefuzz import process
import re

df = None
feature_matrix = None
knn = None

def load_model():
    global df, knn, feature_matrix

    if df is not None:
        # already loaded
        return

    print("📥 Loading movie dataset and model...")
    # Get all movie records from DB
    movies = Movie.objects.all().values()
    df = pd.DataFrame(list(movies))

    if df.empty:
        raise ValueError("⚠️ No movie data found in database! Run `python manage.py import_movies` first.")

    print("✅ Movies loaded from DB:", len(df))

    # Rename columns to match expected names
    df.rename(columns={
        'title': 'Title',
        'genre': 'Genre',
        'imdb_rating': 'IMDb Rating',
        'metascore': 'MetaScore',
        'duration_minutes': 'Duration (minutes)'
    }, inplace=True)
    if 'poster_src' not in df.columns:
        df['poster_src'] = None


    # Drop missing or invalid values
    df = df.dropna(subset=['Genre', 'IMDb Rating'])

    # Encode genres
    genre_encoded = pd.get_dummies(df['Genre'])
    df = pd.concat([df, genre_encoded], axis=1)
    le = LabelEncoder()
    df['Genre_Code'] = le.fit_transform(df['Genre'])
    df = df.reset_index(drop=True)

    # Prepare features
    feature_col = [
        'IMDb Rating', 'MetaScore', 'Duration (minutes)',
        'Action', 'Adventure', 'Animation', 'Biography',
        'Comedy', 'Crime', 'Documentary', 'Drama', 'Family',
        'Fantasy', 'History', 'Horror', 'Musical', 'Mystery',
        'Reality-TV', 'Romance', 'Sci-Fi'
    ]

    X = df[feature_col].astype(float)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    feature_matrix = pd.DataFrame(X_scaled, columns=feature_col)

    # Fit KNN
    knn = NearestNeighbors(metric='euclidean', algorithm='brute')
    knn.fit(feature_matrix)
    print("✅ Movie model loaded successfully with", len(df), "movies.")

def recommend_movies_fuzzy(movie_name, df, knn_model, feature_matrix, n=5, sort_by='IMDb Rating', min_score=70):
    """Recommends similar movies using fuzzy title matching + KNN similarity."""
    if 'Title_lower' not in df.columns:
        df['Title_lower'] = df['Title'].str.lower().str.strip()
        df['Title_clean'] = df['Title_lower'].apply(lambda x: re.sub(r'[^a-z0-9\s]', '', x))

    movie_name_clean = re.sub(r'[^a-z0-9\s]', '', movie_name.lower().strip())

    # Fuzzy match
    best_match, score = process.extractOne(movie_name_clean, df['Title_clean'].tolist())

    if score < min_score:
        return f" No close match found for '{movie_name}'. Try another title."

    print(f"🎯 Closest match found: '{best_match}' (score: {score})")

    idx = df[df['Title_clean'] == best_match].index[0]

    # Find nearest neighbors
    distances, indices = knn_model.kneighbors(feature_matrix.iloc[[idx]], n_neighbors=n+1)
    recommended = df.iloc[indices[0][1:]].drop_duplicates(subset='Title')

    # Sort by IMDb rating
    if sort_by in recommended.columns:
        recommended = recommended.sort_values(by=sort_by, ascending=False)

    return recommended[['Title', 'Genre', 'IMDb Rating', 'MetaScore', 'Duration (minutes)', 'poster_src']]

