from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        from core.recommender import movie_model
        movie_model.load_model()
        print("🚀 Movie model preloaded at startup.")
