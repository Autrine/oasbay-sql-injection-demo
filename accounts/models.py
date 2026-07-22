from django.db import models

# Create your models here.
class Technicians(models.Model):
    class Meta:
        db_table = 'technicians'
    username =  models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    role = models.CharField(max_length=50)