from django.contrib import admin

from .models import Accommodation, Booking, ContactMessage, Destination, Experience, TravelerProfile


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "region")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "region")


@admin.register(Accommodation)
class AccommodationAdmin(admin.ModelAdmin):
    list_display = ("name", "destination", "kind")
    list_filter = ("destination", "kind")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "destination__name")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(TravelerProfile)
class TravelerProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "phone", "home_country")
    search_fields = ("full_name", "user__username", "user__email")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("full_name", "destination", "check_in", "check_out", "status", "created_at")
    list_filter = ("status", "destination", "check_in")
    search_fields = ("full_name", "email", "destination__name")
    filter_horizontal = ("experiences",)
    date_hierarchy = "check_in"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at")
    search_fields = ("subject", "name", "email", "message")
    date_hierarchy = "created_at"
