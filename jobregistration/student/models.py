from django.db import models

# Create your models here.
class Student(models.Model):
    username = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    technologies = models.CharField(max_length=100)
    password = models.CharField(max_length=100,blank=True)
    dob = models.DateField()
    resume = models.FileField(upload_to='resumes/')
    experience_letter = models.FileField(upload_to='experience_letters/')
    email = models.EmailField()
    alternate_email = models.EmailField()
    linkedin_profile = models.URLField(blank=True)
    mobile_number = models.CharField(max_length=13)  # Format: XX-XXXXXXXXXX
    experience = models.PositiveIntegerField()
    remarks = models.TextField(blank=True)
    location = models.CharField(max_length=100)

    class Meta:
        db_table = "students_students"
