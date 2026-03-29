from django.db import models

# Create your models here.
class Gender(models.Model):
    name = models.CharField(max_length=10)
    def __str__(self):
        return self.name
    
class State(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self):
        return self.name

class Qualification(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self):
        return self.name

class Religion(models.Model):
    name = models.CharField(max_length=40)
    def __str__(self):
        return self.name


class ScholarShip(models.Model):
    first_name = models.CharField(max_length=32)
    middle_name = models.CharField(max_length=32)
    last_name = models.CharField(max_length=32)
    father_name = models.CharField(max_length=32)
    mother_name = models.CharField(max_length=32)
    aadhar_number = models.PositiveBigIntegerField(unique=True)
    dob = models.DateField()
    pan_number = models.CharField(max_length=10)
    phone = models.BigIntegerField()
    email = models.EmailField()
    income = models.CharField(max_length=20)
    gender = models.ForeignKey(Gender,on_delete=models.CASCADE)
    address = models.TextField()
    state = models.ForeignKey(State,on_delete=models.CASCADE)
    acc_number = models.PositiveBigIntegerField(unique=True)
    ifsc = models.CharField(max_length=15)
    ten_percentage = models.DecimalField(max_digits=4,decimal_places=1)
    inter_percentage = models.DecimalField(max_digits=4,decimal_places=1)
    qual = models.ForeignKey(Qualification,on_delete=models.CASCADE)
    religion = models.ForeignKey(Religion,on_delete=models.CASCADE)
    degree_percentage = models.DecimalField(max_digits=4,decimal_places=1)
