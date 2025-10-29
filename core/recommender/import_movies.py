import pandas as pd
from core.models import Movie

def import_movies():
    csv_path = r"C:\Users\LENOVO\movie_matcher\core\recommender\movies_combined.csv"
 # 👉 update if needed
    df = pd.read_csv(csv_path)
    df['Poster-src'] = df['Poster-src'].astype(str).str.strip().str.replace('"', '', regex=False)

    print("CSV Columns:", df.columns.tolist())

    for _, row in df.iterrows():
        Movie.objects.update_or_create(
            title=row['Title'],   # note: use 'Title' if your CSV column is Title
            defaults={
                'genre': row.get('Genre', ''),
                'imdb_rating': row.get('IMDb Rating', 0.0),
                'metascore': row.get('MetaScore', 0.0),
                'duration_minutes': row.get('Duration (minutes)', 0),
                'poster_src': row.get('Poster-src', None),  # ✅ use exact CSV header
            }
        )

    print("✅ Movie data imported successfully!")
