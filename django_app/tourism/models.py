from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Destination(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    region = models.CharField(max_length=80, blank=True)
    summary = models.TextField()
    image = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Accommodation(models.Model):
    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name="accommodations"
    )
    name = models.CharField(max_length=140, unique=True)
    slug = models.SlugField(max_length=160, unique=True)
    kind = models.CharField(max_length=40, default="Lodge")
    description = models.TextField(blank=True)
    image = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} — {self.destination.name}"


class Experience(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    description = models.TextField(blank=True)
    image = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class TravelerProfile(models.Model):
    """Extra traveler details: exactly one profile for each Django user."""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="traveler_profile",
    )
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    home_country = models.CharField(max_length=80, blank=True)

    def __str__(self):
        return f"Traveler profile: {self.full_name}"


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"

    # A registered user can make many bookings. Guests can book without an account.
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="travel_bookings",
    )
    destination = models.ForeignKey(
        Destination, on_delete=models.PROTECT, related_name="bookings"
    )
    accommodation = models.ForeignKey(
        Accommodation,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bookings",
    )
    experiences = models.ManyToManyField(
        Experience, blank=True, related_name="bookings"
    )
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    check_in = models.DateField()
    check_out = models.DateField()
    rooms = models.PositiveSmallIntegerField(default=1)
    adults = models.PositiveSmallIntegerField(default=1)
    children = models.PositiveSmallIntegerField(default=0)
    special_requests = models.TextField(blank=True)
    status = models.CharField(
        max_length=12, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        super().clean()
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValidationError({"check_out": "Check-out must be after check-in."})
        if self.check_in and self.check_in < timezone.localdate():
            raise ValidationError({"check_in": "Check-in cannot be in the past."})
        if self.rooms is not None and self.rooms < 1:
            raise ValidationError({"rooms": "At least one room is required."})
        if self.adults is not None and self.adults < 1:
            raise ValidationError({"adults": "At least one adult is required."})
        if (
            self.accommodation_id
            and self.destination_id
            and self.accommodation.destination_id != self.destination_id
        ):
            raise ValidationError({"accommodation": "Choose accommodation in the selected destination."})

    def __str__(self):
        return f"{self.full_name} — {self.destination} ({self.check_in})"


class ContactMessage(models.Model):
    # One account can send multiple messages; public visitors may write anonymously.
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="travel_messages",
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
