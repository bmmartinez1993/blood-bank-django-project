from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

from location.models import Clinic, Region, SubRegion
from shared.enums import BLOOD_TYPES, BLOOD_DONATION_STATUS, BLOOD_REQUEST_STATUS


class ClinicBlood(models.Model):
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


class BloodRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blood_requests')
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPES)
    quantity = models.PositiveIntegerField()
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='blood_requests')
    subregion = models.ForeignKey(SubRegion, on_delete=models.CASCADE, related_name='blood_requests')
    status = models.CharField(max_length=20, default='Pending', choices=BLOOD_REQUEST_STATUS)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.blood_type} - {self.status}"


class DonorRegistration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donor_registrations')
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPES)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='donor_registrations')
    subregion = models.ForeignKey(SubRegion, on_delete=models.CASCADE, related_name='donor_registrations')
    status = models.CharField(max_length=20, default='Pending', choices=BLOOD_DONATION_STATUS)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.blood_type} - {self.status}"
