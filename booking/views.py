from datetime import date, datetime, timedelta
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils.translation import gettext as _

from .models import Service, Appointment, ContactMessage
from .forms import BookingForm, ContactForm
from .utils import get_available_slots
from .emails import send_customer_confirmation, send_owner_notification


def home(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'booking/home.html', {'services': services})


def book_service(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'booking/book.html', {'services': services})


def book_calendar(request, service_id):
    service = get_object_or_404(Service, pk=service_id, is_active=True)

    selected_date_str = request.GET.get('date')
    selected_date = None
    slots = []

    # Default to tomorrow
    min_date = date.today() + timedelta(days=1)

    if selected_date_str:
        try:
            selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
            if selected_date >= min_date:
                slots = get_available_slots(selected_date, service)
        except ValueError:
            selected_date = None

    return render(request, 'booking/calendar.html', {
        'service': service,
        'selected_date': selected_date,
        'slots': slots,
        'min_date': min_date.isoformat(),
    })


def book_confirm(request, service_id):
    service = get_object_or_404(Service, pk=service_id, is_active=True)

    date_str = request.GET.get('date') or request.POST.get('date')
    time_str = request.GET.get('time') or request.POST.get('time')

    if not date_str or not time_str:
        return redirect('book_calendar', service_id=service_id)

    try:
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        start_time = datetime.strptime(time_str, '%H:%M').time()
    except ValueError:
        return redirect('book_calendar', service_id=service_id)

    end_dt = datetime.combine(selected_date, start_time) + timedelta(minutes=service.duration_minutes)
    end_time = end_dt.time()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            # Double-check slot is still available
            available = get_available_slots(selected_date, service)
            if (start_time, end_time) not in available:
                messages.error(request, _('Dieser Termin wurde leider zwischenzeitlich vergeben. Bitte wähle einen anderen.'))
                return redirect('book_calendar', service_id=service_id)

            appointment = Appointment.objects.create(
                service=service,
                customer_name=form.cleaned_data['customer_name'],
                customer_email=form.cleaned_data['customer_email'],
                customer_phone=form.cleaned_data['customer_phone'],
                date=selected_date,
                start_time=start_time,
                end_time=end_time,
                notes=form.cleaned_data['notes'],
                status='confirmed',
            )
            send_customer_confirmation(appointment)
            send_owner_notification(appointment)
            return redirect('book_success', pk=appointment.pk)
    else:
        form = BookingForm()

    return render(request, 'booking/confirm.html', {
        'service': service,
        'selected_date': selected_date,
        'start_time': start_time,
        'end_time': end_time,
        'form': form,
        'date_str': date_str,
        'time_str': time_str,
    })


def book_success(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    return render(request, 'booking/success.html', {'appointment': appointment})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message'],
            )
            messages.success(request, _('Deine Nachricht wurde gesendet. Wir melden uns bald!'))
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'booking/contact.html', {'form': form})
