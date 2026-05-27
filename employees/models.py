from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)
    salary = models.FloatField()

    def __str__(self):
        return self.name
