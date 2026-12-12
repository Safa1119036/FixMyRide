from django.contrib import admin
from vehicles.models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("registration_number", "owner", "vehicle_type", "brand", "model", "manufacture_year")
    list_filter = ("vehicle_type", "brand")
    search_fields = ("registration_number", "owner__username", "brand", "model")
