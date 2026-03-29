from django.db import models

# Create your models here.
class Travels(models.Model):
    name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    bus_type = models.CharField(max_length=100)
    driver_number = models.CharField(max_length=100)
    bus_number = models.CharField(max_length=100)
    seats=models.IntegerField()
    

    def __str__(self):
        return self.name