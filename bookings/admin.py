from django.contrib import admin
from bookings.models import Booking, Invoice, RepairUpdate


class RepairUpdateInline(admin.TabularInline):
    model = RepairUpdate
    extra = 0
    readonly_fields = ("created_at",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "vehicle", "service", "appointment_at", "status", "assigned_mechanic")
    list_filter = ("status", "appointment_at")
    search_fields = ("customer__username", "vehicle__registration_number", "service__name")
    inlines = [RepairUpdateInline]


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("invoice_number", "booking", "labor_cost", "parts_cost", "tax_amount", "is_paid", "issued_at")
    list_filter = ("is_paid", "issued_at")
    search_fields = ("invoice_number",)
