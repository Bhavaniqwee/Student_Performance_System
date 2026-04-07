from django.db import models

# Create your models here.
class Student(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    batch=models.IntegerField()
    parent_phone=models.CharField(max_length=15)

    def __str__(self):
        return self.name
