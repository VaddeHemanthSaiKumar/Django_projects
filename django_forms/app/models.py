from django.db import models

# Create your models here.
class Gender(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class State(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class Qualification(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class Religion(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class Scholarship(models.Model):
    first_name = models.CharField(max_length=20)
    middle_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    father_name = models.CharField(max_length=20)
    mother_name = models.CharField(max_length=20)
    aadhaar_number = models.PositiveBigIntegerField(unique=True)
    dob = models.DateField()
    pan_number = models.CharField(max_length=10, unique=True)
    phone=models.BigIntegerField(max_length=20)
    email = models.EmailField()
    income= models.CharField(max_length=20)
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)
    address = models.TextField()
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    account_number = models.CharField(max_length=20, unique=True)
    ifsc= models.CharField(max_length=20)
    tenth_percentage=models.DecimalField(max_digits=5, decimal_places=2)
    inter_percentage=models.DecimalField(max_digits=5, decimal_places=2)
    qual = models.ForeignKey(Qualification, on_delete=models.CASCADE)
    religion = models.ForeignKey(Religion, on_delete=models.CASCADE)
    degree_percentage=models.DecimalField(max_digits=5, decimal_places=2)
    