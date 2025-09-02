from django.db import models
from django.contrib.auth.models import User
from patient_portal.models import Specialty

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, default="Doctor")  # give a default for the string
    qualification = models.CharField(max_length=200, default="MBBS")
    specialty = models.ForeignKey (
        Specialty,
        on_delete=models.CASCADE,
        related_name='doctor_portal_doctors',
        null=True,  # allow empty value temporarily
    blank=True
    )
    def __str__(self):
        return f"Dr. {self.name} - {self.specialty.name}"
