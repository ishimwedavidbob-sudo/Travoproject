from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import redirect_to_login
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from .forms import BookingForm, ContactForm, RegistrationForm, TravelerProfileForm
from .models import Accommodation, Booking, Destination, Experience, TravelerProfile


def home(request):
    destinations = Destination.objects.all()[:6]
    experiences = Experience.objects.all()
    return render(request, "tourism/home.html", {
        "destinations": destinations,
        "experiences": experiences,
    })


def destination_list(request):
    destinations = Destination.objects.annotate(
        accommodation_count=Count("accommodations", distinct=True),
    )
    return render(request, "tourism/destination_list.html", {"destinations": destinations})


def destination_detail(request, slug):
    destination = get_object_or_404(
        Destination.objects.prefetch_related("accommodations"), slug=slug
    )
    return render(request, "tourism/destination_detail.html", {"destination": destination})


def accommodation_detail(request, slug):
    accommodation = get_object_or_404(
        Accommodation.objects.select_related("destination"), slug=slug
    )
    return render(request, "tourism/accommodation_detail.html", {"accommodation": accommodation})


def experience_detail(request, slug):
    experience = get_object_or_404(Experience, slug=slug)
    return render(request, "tourism/experience_detail.html", {"experience": experience})


def legacy_page(request, page):
    """Keep the prototype's old .html links working on the Django site."""
    page_key = page.casefold()
    destinations = {
        "volcanoes": "volcanoes",
        "akagera": "akagera",
        "nyungwe": "nyungwe",
        "lakekivu": "lake-kivu",
        "kigali": "kigali",
        "kingspalace": "kings-palace",
    }
    stays = {
        "fivevolcanoesboutiquehotel": "five-volcanoes-boutique-hotel",
        "mountaingorillaview": "mountain-gorilla-view-lodge",
        "sabyinyo": "sabyinyo-silverback-lodge",
        "davinci": "da-vinci-gorilla-lodge",
        "virunga": "virunga-lodge",
        "volcana": "volcana-lodge",
        "ruzizi": "ruzizi-tented-lodge",
        "akageragamelodge": "akagera-game-lodge",
        "magashi": "magashi-safari-camp",
        "akageraparkinn": "akagera-park-inn",
        "parkinn": "akagera-park-inn",
        "oneandonlynyungwe": "one-only-nyungwe-house",
        "gisakuraguesthouse": "gisakura-guest-house",
        "migano": "migano-hotel",
        "lakekivuserenahotel": "lake-kivu-serena-hotel",
        "cleolakekivuhotel": "cleo-lake-kivu-hotel",
        "luxlakekivuresort": "lux-lake-kivu-resort",
        "paradisemalahide": "paradise-malahide",
        "lapaillotte": "la-paillotte-lodge",
        "kigalimarriotthotel": "kigali-marriott-hotel",
        "kigaliserenahotel": "kigali-serena-hotel",
        "nyanzaheritagehotel": "nyanza-heritage-hotel",
        "dayenuhotel": "dayenu-hotel-nyanza",
    }
    if page_key in destinations:
        return redirect("destination_detail", slug=destinations[page_key])
    if page_key == "heritagerestaurant":
        return redirect("experience_detail", slug="heritage-restaurant-visit")
    if page_key in stays:
        return redirect("accommodation_detail", slug=stays[page_key])
    raise Http404("This legacy Travo page has not been migrated yet.")


@require_http_methods(["GET", "POST"])
def booking_create(request):
    initial = {}
    if request.method == "GET":
        destination_id = request.GET.get("destination")
        accommodation_id = request.GET.get("accommodation")
        if destination_id and Destination.objects.filter(pk=destination_id).exists():
            initial["destination"] = destination_id
            if accommodation_id and Accommodation.objects.filter(
                pk=accommodation_id, destination_id=destination_id
            ).exists():
                initial["accommodation"] = accommodation_id
        elif accommodation_id:
            stay = Accommodation.objects.filter(pk=accommodation_id).first()
            if stay:
                initial["destination"] = stay.destination_id
                initial["accommodation"] = stay.pk
        selected_experience = request.GET.get("experience")
        if selected_experience:
            experience = Experience.objects.filter(name__iexact=selected_experience).first()
            if experience:
                initial["experiences"] = [experience.pk]
    if request.user.is_authenticated:
        try:
            initial["full_name"] = request.user.traveler_profile.full_name
            initial["phone"] = request.user.traveler_profile.phone
        except TravelerProfile.DoesNotExist:
            initial["full_name"] = request.user.get_full_name()
        initial["email"] = request.user.email

    form = BookingForm(request.POST or None, initial=initial if request.method == "GET" else None)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        if request.user.is_authenticated:
            booking.user = request.user
        booking.save()
        form.save_m2m()
        request.session["last_booking_id"] = booking.pk
        messages.success(request, "Your booking request was received.")
        return redirect("booking_confirmation", pk=booking.pk)
    return render(request, "tourism/booking_form.html", {"form": form})


def booking_confirmation(request, pk):
    booking = get_object_or_404(
        Booking.objects.select_related("destination", "accommodation").prefetch_related("experiences"),
        pk=pk,
    )
    allowed = (
        request.user.is_staff
        or (request.user.is_authenticated and booking.user_id == request.user.pk)
        or request.session.get("last_booking_id") == booking.pk
    )
    if not allowed:
        return redirect("home")
    return render(request, "tourism/booking_confirmation.html", {"booking": booking})


def my_bookings(request):
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    bookings = request.user.travel_bookings.select_related(
        "destination", "accommodation"
    ).prefetch_related("experiences")
    return render(request, "tourism/my_bookings.html", {"bookings": bookings})


@login_required
@require_http_methods(["GET", "POST"])
def traveler_profile(request):
    profile, _ = TravelerProfile.objects.get_or_create(
        user=request.user,
        defaults={"full_name": request.user.get_full_name() or request.user.username},
    )
    form = TravelerProfileForm(request.POST or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your traveler profile has been updated.")
        return redirect("traveler_profile")
    return render(request, "tourism/profile.html", {"form": form})


@require_http_methods(["GET", "POST"])
def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        contact_message = form.save(commit=False)
        if request.user.is_authenticated:
            contact_message.submitted_by = request.user
        contact_message.save()
        messages.success(request, "Thanks for contacting Travo. Your message was sent.")
        return redirect("contact")
    return render(request, "tourism/contact.html", {"form": form})


@require_http_methods(["GET", "POST"])
def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save(commit=False)
        user.email = form.cleaned_data["email"]
        user.first_name = form.cleaned_data["full_name"]
        user.save()
        TravelerProfile.objects.create(
            user=user,
            full_name=form.cleaned_data["full_name"],
            phone=form.cleaned_data["phone"],
        )
        login(request, user)
        messages.success(request, "Your Travo account is ready.")
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})


@staff_member_required
def dashboard(request):
    bookings = Booking.objects.select_related("destination").order_by("check_in")
    context = {
        "booking_count": Booking.objects.count(),
        "pending_count": Booking.objects.filter(status=Booking.Status.PENDING).count(),
        "destination_count": Destination.objects.count(),
        "traveler_count": TravelerProfile.objects.count(),
        "upcoming_bookings": bookings.filter(check_in__gte=timezone.localdate())[:8],
        "popular_destinations": Destination.objects.annotate(
            booking_count=Count("bookings", distinct=True)
        ).order_by("-booking_count", "name")[:5],
    }
    return render(request, "tourism/dashboard.html", context)
