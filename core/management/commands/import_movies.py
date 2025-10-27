from django.core.management.base import BaseCommand
import pandas as pd
from core.models import Movie

class Command(BaseCommand):
    help = "Import movies from CSV into the database"

    def handle(self, *args, **options):
        csv_path = "core/recommender/movies_combined.csv"
        df = pd.read_csv(csv_path)

        df = df.dropna(subset=['Title', 'Genre', 'IMDb Rating'])

        count = 0
        for _, row in df.iterrows():
            Movie.objects.update_or_create(
                title=row['Title'],
                defaults={
                    'genre': row['Genre'],
                    'imdb_rating': row['IMDb Rating'],
                    'metascore': row.get('MetaScore', None),
                    'duration_minutes': row.get('Duration (minutes)', None),
                }
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f"✅ Imported {count} movies into the database."))
