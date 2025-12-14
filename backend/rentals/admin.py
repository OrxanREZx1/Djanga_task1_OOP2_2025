from django.contrib import admin
from .models import Car, Booking

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("make", "model", "year", "plate_number", "daily_rate")
    search_fields = ("make", "model", "plate_number")
    list_filter = ("year",)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("car", "customer_name", "start_date", "end_date", "total_price", "status")
    search_fields = ("customer_name", "customer_email", "car__plate_number")
    list_filter = ("status", "start_date")
    date_hierarchy = "start_date"
