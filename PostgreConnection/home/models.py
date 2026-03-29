from django.db import models

# Create your models here.
class Employee_details(models.Model):
    name = models.CharField(max_length=32)
    phone=models.BigIntegerField()
    email = models.EmailField(unique=True)
    description = models.TextField(max_length=100)
    doj=models.DateField()
    salary=models.PositiveBigIntegerField(default=50000)
