from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import BootstrapAuthenticationForm

urlpatterns = [
    path("", views.home, name="home"),
    path("destinations/", views.destination_list, name="destination_list"),
    path("destinations/<slug:slug>/", views.destination_detail, name="destination_detail"),
    path("accommodations/<slug:slug>/", views.accommodation_detail, name="accommodation_detail"),
    path("experiences/<slug:slug>/", views.experience_detail, name="experience_detail"),
    path("book/", views.booking_create, name="booking_create"),
    path("bookings/<int:pk>/confirmation/", views.booking_confirmation, name="booking_confirmation"),
    path("my-bookings/", views.my_bookings, name="my_bookings"),
    path("profile/", views.traveler_profile, name="traveler_profile"),
    path("contact/", views.contact, name="contact"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html", authentication_form=BootstrapAuthenticationForm), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    # Legacy prototype URLs now resolve to the corresponding Django pages.
    path("travo.html", views.home, name="legacy_home"),
    path("destinations.html", views.destination_list, name="legacy_destinations"),
    path("forms.html", views.booking_create, name="legacy_booking"),
    path("contacts.html", views.contact, name="legacy_contact"),
    path("admin.html", views.dashboard, name="legacy_admin"),
    path("admni.html", views.dashboard, name="legacy_dashboard"),
    path("rooms.html", views.destination_list, name="legacy_rooms"),
    path("gallery.html", views.destination_list, name="legacy_gallery"),
    path("<str:page>.html", views.legacy_page, name="legacy_page"),
]
