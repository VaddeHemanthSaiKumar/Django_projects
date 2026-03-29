from django.db import models

# Create your models here.
class Movie_db(models.Model):
    name = models.CharField(max_length=100)
    budget = models.IntegerField()
    cast = models.CharField(max_length=100)
    director = models.CharField(max_length=100)

    def __str__(self):
        return self.name