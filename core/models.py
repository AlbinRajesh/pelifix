from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100)
    imdb_rating = models.FloatField(null=True, blank=True)
    metascore = models.FloatField(null=True, blank=True)
    duration_minutes = models.FloatField(null=True, blank=True)
    poster_src = models.URLField(null=True, blank=True)  #

    def __str__(self):
        return self.title