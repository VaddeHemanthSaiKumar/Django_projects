from django.db import models

# Create your models here.
class Student_Db(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    qualification = models.CharField(max_length=100)
    stream = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)