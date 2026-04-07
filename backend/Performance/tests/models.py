from django.db import models
from students.models import Student

class Test(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    week = models.IntegerField()
    marks = models.IntegerField()

    def __str__(self):
        return f"{self.student.name} - Week {self.week} - {self.marks}"