from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.utils import timezone

from .models import Booking, ContactMessage, Destination, TravelerProfile


class BootstrapFormMixin:
    def apply_bootstrap_classes(self):
        for field in self.fields.values():
            if isinstance(field.widget, (forms.CheckboxInput, forms.CheckboxSelectMultiple)):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"


class BookingForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "destination", "accommodation", "check_in", "check_out",
            "rooms", "adults", "children", "experiences",
            "full_name", "email", "phone", "special_requests",
        ]
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date", "min": timezone.localdate().isoformat()}),
            "check_out": forms.DateInput(attrs={"type": "date", "min": timezone.localdate().isoformat()}),
            "experiences": forms.CheckboxSelectMultiple(),
            "special_requests": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {"experiences": "Experiences to include"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["destination"].queryset = Destination.objects.all()
        self.fields["accommodation"].required = False
        self.fields["accommodation"].empty_label = "No accommodation selected"
        self.fields["accommodation"].help_text = "Choose a stay in the destination you selected."
        selected_destination = self.data.get("destination") or self.initial.get("destination")
        if selected_destination:
            try:
                destination_id = int(selected_destination)
            except (TypeError, ValueError):
                self.fields["accommodation"].queryset = self.fields["accommodation"].queryset.none()
            else:
                self.fields["accommodation"].queryset = self.fields["accommodation"].queryset.filter(
                    destination_id=destination_id
                )
        self.fields["experiences"].required = False
        self.fields["rooms"].widget.attrs["min"] = 1
        self.fields["adults"].widget.attrs["min"] = 1
        self.fields["children"].widget.attrs["min"] = 0
        self.apply_bootstrap_classes()

    def clean(self):
        cleaned = super().clean()
        start, end = cleaned.get("check_in"), cleaned.get("check_out")
        if start and end and end <= start:
            self.add_error("check_out", "Check-out must be after check-in.")
        if start and start < timezone.localdate():
            self.add_error("check_in", "Check-in cannot be in the past.")
        destination = cleaned.get("destination")
        accommodation = cleaned.get("accommodation")
        if destination and accommodation and accommodation.destination_id != destination.id:
            self.add_error("accommodation", "Choose accommodation in the selected destination.")
        return cleaned


class ContactForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap_classes()


class TravelerProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = TravelerProfile
        fields = ["full_name", "phone", "home_country"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap_classes()


class RegistrationForm(BootstrapFormMixin, UserCreationForm):
    full_name = forms.CharField(max_length=120)
    email = forms.EmailField()
    phone = forms.CharField(max_length=30, required=False)

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "full_name", "email", "phone")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap_classes()


class BootstrapAuthenticationForm(BootstrapFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap_classes()
