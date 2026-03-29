from django.db import models

# Create your models here.
class Employee_details(models.Model):
    name = models.CharField(max_length=32)
    phone = models.BigIntegerField()
    description = models.CharField(max_length=100)
    doj = models.DateField()
    email = models.EmailField()
    # adding fields
    sal = models.PositiveIntegerField(default=300000)

