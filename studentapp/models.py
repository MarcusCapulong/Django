from django.db import models


# Create your models here.
class StudentRecord(models.Model):
    full_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=10)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=10)
    date_registered = models.CharField(max_length=100)
def __str__(self):
        return self.full_name
    