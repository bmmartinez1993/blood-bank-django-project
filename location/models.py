from django.db import models


class Region(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class SubRegion(models.Model):
    name = models.CharField(max_length=255)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='subregions')

    def __str__(self):
        return self.name

    class Meta:
        unique_together = ('name', 'region')


class Clinic(models.Model):
    CLINIC_TYPES = [
        ('General', 'General'),
        ('Specialized', 'Specialized'),
        ('Emergency', 'Emergency'),
    ]

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    clinic_type = models.CharField(max_length=20, choices=CLINIC_TYPES, default='General')

    address = models.CharField(max_length=500)  # Expected format: Street, City, Zip Code
    latitude = models.FloatField()
    longitude = models.FloatField()
    subregion = models.ForeignKey(SubRegion, on_delete=models.CASCADE, related_name='clinics')

    phone_number = models.CharField(max_length=15)
    email_address = models.EmailField(blank=True)
    website_url = models.URLField(blank=True)
    extra_contact_info = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        unique_together = ('name', 'subregion')
