from django.db import models

# Create your models here.
class Student_Db(models.Model):
    name = models.CharField(max_length=32)
    phone = models.PositiveIntegerField()
    email = models.EmailField()
    dob = models.DateField()
    qualification = models.CharField(max_length=100)
    stream = models.CharField(max_length=100)
    gender = models.CharField(max_length=7)
    
