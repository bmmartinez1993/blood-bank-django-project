from django.db import models
from location.models import Clinic


class ClinicBlood(models.Model):
    BLOOD_TYPES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ]

    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE, related_name='clinic_blood')
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPES)
    quantity = models.PositiveIntegerField(default=0)  # Number of units of blood available in the clinic.

    class Meta:
        unique_together = ('clinic', 'blood_type')  # Ensure each clinic has only one record per blood type.

    def __str__(self):
        return f"{self.blood_type} - {self.clinic.name}: {self.quantity} units"

    def decrease_quantity(self, amount):
        """Decrease the quantity of blood when a patient requests it."""
        if self.quantity >= amount:
            self.quantity -= amount
            self.save()
        else:
            raise ValueError("Not enough blood available.")

    def increase_quantity(self, amount):
        """Increase the quantity of blood when a donor gives blood."""
        self.quantity += amount
        self.save()
