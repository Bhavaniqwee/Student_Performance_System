from django.db import models
from students.models import Student

class Assignment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    submitted = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.name} - {self.title}"