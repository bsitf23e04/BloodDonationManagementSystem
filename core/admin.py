from django.contrib import admin

from .models import BloodRequest, BloodStock, DonationHistory, Donor, Hospital, Notification, Patient


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'blood_group', 'city', 'phone', 'is_available', 'last_donation_date')
    list_filter = ('blood_group', 'city', 'is_available', 'gender')
    search_fields = ('full_name', 'phone', 'city')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'city', 'phone', 'created_at')
    search_fields = ('full_name', 'phone', 'city')


@admin.register(BloodStock)
class BloodStockAdmin(admin.ModelAdmin):
    list_display = ('blood_group', 'units_available', 'updated_at')


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('patient', 'required_blood_group', 'quantity', 'city', 'emergency_level', 'status', 'created_at')
    list_filter = ('required_blood_group', 'emergency_level', 'status', 'city')
    search_fields = ('patient__full_name', 'hospital_name', 'city')


@admin.register(DonationHistory)
class DonationHistoryAdmin(admin.ModelAdmin):
    list_display = ('donor', 'blood_group', 'quantity', 'donation_date', 'hospital')
    list_filter = ('blood_group', 'donation_date')
    search_fields = ('donor__full_name', 'hospital__name')


admin.site.register(Hospital)
admin.site.register(Notification)

# Register your models here.
