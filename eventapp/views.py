from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from .models import Event
from .forms import BookingForm


# Create your views here.
def index(request):
    return render(request, 'index.html', {'featured_events': Event.objects.all()[:3]})

def about(request):
    return render(request, 'about.html')

def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your booking request has been received. We look forward to seeing you!')
            return redirect('booking')
    else:
        form = BookingForm()

    return render(request, "booking.html", {"form": form})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            send_mail(f'Evently message from {name}', f'{message}\n\nReply to: {email}', settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_EMAIL], fail_silently=False)
            messages.success(request, 'Thanks for reaching out. Your message has been sent.')
            return redirect('contact')
        messages.error(request, 'Please complete every field before sending your message.')
    return render(request, 'contact.html')

def events(request):
    
    dict_eve = {
        'eve': Event.objects.all()
    }
    return render(request, 'events.html', dict_eve)
