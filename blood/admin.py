from django.contrib import admin
from django import forms

from .models import BloodRequest, DonorRegistration, DonationDetails, BloodRequestDetails
from .models import ClinicBlood


@admin.register(ClinicBlood)
class ClinicBloodAdmin(admin.ModelAdmin):
    list_display = ('clinic', 'blood_type', 'quantity', 'clinic_region', 'clinic_subregion',)
    list_filter = ('clinic', 'blood_type')
    search_fields = ('clinic__name', 'blood_type')
    ordering = ('clinic', 'blood_type')

    def clinic_region(self, obj):
        return obj.clinic.subregion.region.name if obj.clinic.subregion.region else None

    def clinic_subregion(self, obj):
        return obj.clinic.subregion.name if obj.clinic.subregion else None

    clinic_region.short_description = 'Clinic Region'
    clinic_subregion.short_description = 'Clinic Subregion'


class _BloodRequestDetailsInline(admin.StackedInline):
    model = BloodRequestDetails
    extra = 1
    fields = ('pickup_clinic', 'pickup_date', 'pickup_time', 'description')
    verbose_name = "Pickup Details"


class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ['uuid', 'user', 'blood_type', 'quantity', 'status', 'created_at']
    list_filter = ['status', 'blood_type', 'region', 'subregion']
    search_fields = ['uuid', 'user__username', 'blood_type', 'region', 'subregion']
    inlines = [_BloodRequestDetailsInline]


class _DonationDetailsInline(admin.StackedInline):
    model = DonationDetails
    extra = 1
    fields = ('appointment_clinic', 'appointment_date', 'appointment_time', 'description')
    verbose_name = "Appointment Details"


class DonorRegistrationAdmin(admin.ModelAdmin):
    list_display = ('uuid', 'user', 'blood_type', 'region', 'subregion', 'status', 'donation_details', 'created_at')
    list_filter = ('status', 'blood_type', 'region', 'subregion')
    search_fields = ('uuid', 'user__username', 'user__email', 'blood_type')
    inlines = [_DonationDetailsInline]


admin.site.register(BloodRequest, BloodRequestAdmin)
admin.site.register(DonorRegistration, DonorRegistrationAdmin)
