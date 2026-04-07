from django.db import models
from students.models import Student

# Create your models here.
class Attendance(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE,null=True)
    date=models.DateField()
    STATUS_CHOICES=[('A','Absent'),('P','Present')]
    status=models.CharField(max_length=1,choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"