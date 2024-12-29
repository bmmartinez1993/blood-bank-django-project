from django.contrib import admin
from .models import Region, SubRegion, Clinic


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(SubRegion)
class SubRegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'region')
    list_filter = ('region',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ('name', 'subregion', 'address', 'phone_number', 'clinic_type')
    list_filter = ('clinic_type', 'subregion')
    search_fields = ('name', 'address', 'phone_number')
    ordering = ('name',)
