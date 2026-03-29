from django.db import models

# Create your models here.
class Brands_db(models.Model):
    name = models.CharField(max_length=100)
    brand=models.CharField(max_length=100)
    price=models.IntegerField()
    ram=models.CharField(max_length=100)
    rom=models.CharField(max_length=100)
    battery=models.CharField(max_length=100, default='4000mAh')
    camera=models.CharField(max_length=100, default='48MP')
    processor=models.CharField(max_length=100, default='MediaTek Helio G80')
    display=models.CharField(max_length=100, default='6.5 inches')
    warranty=models.CharField(max_length=100, default='1 year')


    def __str__(self):
        return self.name