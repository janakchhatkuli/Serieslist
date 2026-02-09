from django.db import models

class Series(models.Model):
    title = models.CharField(max_length=100)
    platform = models.CharField(max_length=50)
    seasons = models.IntegerField()
    genre = models.CharField(max_length=50)

    def __str__(self):
        return self.title
