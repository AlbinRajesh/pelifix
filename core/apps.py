from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Import and load model only once when Django starts
        try:
            from core.recommender.movie_model import load_model
            print("⚙️ Initializing movie recommender model...")
            load_model()
            print("✅ Movie recommender model ready!")
        except Exception as e:
            print(f"⚠️ Could not load movie model on startup: {e}")