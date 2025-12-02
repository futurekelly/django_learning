from django.db import models

class Student(models.Model):
    first_name=models.TextField()
    last_name=models.TextField()
    age=models.IntegerField(default=0)
    username=models.CharField(max_length=10)
    password=models.CharField(max_length=10,default='password123')


# Create your models here.
