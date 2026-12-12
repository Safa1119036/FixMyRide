from django.contrib import admin
from garage.models import Service, ServiceCenter


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 1


@admin.register(ServiceCenter)
class ServiceCenterAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "phone", "manager", "is_active")
    list_filter = ("city", "is_active")
    search_fields = ("name", "address", "city")
    inlines = [ServiceInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "center", "estimated_cost", "estimated_duration_minutes", "is_active")
    list_filter = ("center", "is_active")
    search_fields = ("name", "center__name")
