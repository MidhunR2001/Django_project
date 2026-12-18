from django import forms

from .models import Booking
from django.utils import timezone

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('customer_name', 'customer_phone', 'Event_name', 'booking_date')
        labels = {'Event_name': 'Event'}
        widgets = {
            'customer_name': forms.TextInput(attrs={'placeholder': 'Your full name', 'class': 'form-control'}),
            'customer_phone': forms.TelInput(attrs={'placeholder': 'Your phone number', 'class': 'form-control'}),
            'Event_name': forms.Select(attrs={'class': 'form-control'}),
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'min': timezone.localdate().isoformat()}),
        }

    def clean_booking_date(self):
        date = self.cleaned_data['booking_date']
        if date < timezone.localdate():
            raise forms.ValidationError('Choose today or a future date.')
        return date
