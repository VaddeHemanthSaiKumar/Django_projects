from django.db import models

# Create your models here.
class User_Data(models.Model):
    first_name = models.CharField(max_length=32)
    last_name = models.CharField(max_length=32)
    father_name = models.CharField(max_length=32)
    dob = models.DateField()
    address = models.TextField()
    phone = models.BigIntegerField()
    image = models.ImageField(upload_to="profiles")

    