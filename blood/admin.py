from django.contrib import admin

from .models import BloodRequest, DonorRegistration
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


class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ['user', 'user__email', 'blood_type', 'quantity', 'status', 'created_at']
    list_filter = ['status', 'blood_type', 'region', 'subregion']
    search_fields = ['user__username', 'blood_type', 'region', 'subregion']


class DonorRegistrationAdmin(admin.ModelAdmin):
    list_display = ['user', 'user__email', 'blood_type', 'status', 'created_at']
    list_filter = ['status', 'blood_type', 'region', 'subregion']
    search_fields = ['user__username', 'blood_type', 'region', 'subregion']


admin.site.register(BloodRequest, BloodRequestAdmin)
admin.site.register(DonorRegistration, DonorRegistrationAdmin)
