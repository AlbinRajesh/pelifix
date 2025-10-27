import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import LabelEncoder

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
    df = pd.read_csv("core/recommender/movies_combined.csv")
    print("📂 Loading dataset...")
    print("✅ CSV found, shape:", pd.read_csv("core/recommender/movies_combined.csv").shape)
    df = df.dropna(subset=['Genre', 'IMDb Rating'])
    print("Movies loaded:", len(df))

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

def recommend_movies_fuzzy(movie_name, df, knn_model, feature_matrix, n=5, sort_by='IMDb Rating'):
    # Create lowercase version of titles for matching
    if 'Title_lower' not in df.columns:
        df['Title_lower'] = df['Title'].str.lower().str.strip()
    
    # Clean the input movie name
    movie_name_clean = movie_name.lower().strip()
    movie_name_clean = re.sub(r'[^a-z0-9\s]', '', movie_name_clean)
    
    # Clean the dataframe titles
    if 'Title_clean' not in df.columns:
        df['Title_clean'] = df['Title_lower'].apply(lambda x: re.sub(r'[^a-z0-9\s]', '', x))
    
    # Fuzzy match
    best_match, score = process.extractOne(movie_name_clean, df['Title_clean'].tolist())
    
    if score < 60:
        return f"No close match found for '{movie_name}'. Try another title."  
    
    print(f"🎯 Closest match found: '{best_match}' (score: {score})")
    
    # Get index
    idx = df[df['Title_clean'] == best_match].index[0]
    
    # Find neighbors
    distances, indices = knn_model.kneighbors(feature_matrix.iloc[[idx]], n_neighbors=n+1)
    
    # Recommendations
    recommended = df.iloc[indices[0][1:]].drop_duplicates(subset='Title')
    
    if sort_by in recommended.columns:
        recommended = recommended.sort_values(by=sort_by, ascending=False)
    
    return recommended[['Title', 'Genre', 'IMDb Rating', 'MetaScore', 'Duration (minutes)']]
if __name__ == "__main__":
    load_model()
    results = recommend_movies_fuzzy("Inception", df, knn, feature_matrix)
    print("\n🎬 Recommended Movies:")
    print(results)