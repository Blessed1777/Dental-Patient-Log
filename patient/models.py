from django.db import models
from django.core.validators import RegexValidator

# Create your models here.
class Patient(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )

    full_name = models.CharField(max_length=120)
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=20, validators=[RegexValidator(regex=r'^\+?\d{7,15}$',message="Enter a valid phone number.")])
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)

    medical_notes = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=20, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class Visit(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='visits')
    visit_date = models.DateField()
    complaint = models.CharField(max_length=255)
    diagnosis = models.CharField(max_length=255)
    treatment = models.TextField()

    doctor_name = models.CharField(max_length=100, blank=True)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    next_appointment_date = models.DateField(blank=True, null=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.full_name} — {self.visit_date}"
