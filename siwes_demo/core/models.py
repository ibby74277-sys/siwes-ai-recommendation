from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    program = models.CharField(max_length=100, default="Computer Science")
    skills = models.TextField(help_text="Type like: Python, Excel, SQL")
    location_pref = models.CharField(max_length=50, default="Lagos")

class JobListing(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    required_skills = models.TextField(help_text="Type like: Python, Excel")
    location = models.CharField(max_length=50)
    itf_approved = models.BooleanField(default=True)