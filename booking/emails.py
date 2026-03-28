from django.core.mail import send_mail
from django.conf import settings
from django.utils.translation import gettext as _


def send_customer_confirmation(appointment):
    subject = _('Buchungsbestätigung – Nail Studio')
    message = _(
        'Hallo %(name)s,\n\n'
        'deine Buchung wurde erfolgreich bestätigt!\n\n'
        'Service: %(service)s\n'
        'Datum: %(date)s\n'
        'Uhrzeit: %(time)s Uhr\n'
        'Dauer: %(duration)s Minuten\n\n'
        'Bis bald!\n'
        'Dein Nail Studio Team'
    ) % {
        'name': appointment.customer_name,
        'service': appointment.service.name_de,
        'date': appointment.date.strftime('%d.%m.%Y'),
        'time': appointment.start_time.strftime('%H:%M'),
        'duration': appointment.service.duration_minutes,
    }
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [appointment.customer_email], fail_silently=True)


def send_owner_notification(appointment):
    subject = f'Neue Buchung: {appointment.customer_name} – {appointment.date.strftime("%d.%m.%Y")}'
    message = (
        f'Neue Buchung eingegangen!\n\n'
        f'Kunde: {appointment.customer_name}\n'
        f'E-Mail: {appointment.customer_email}\n'
        f'Telefon: {appointment.customer_phone}\n'
        f'Service: {appointment.service.name_de}\n'
        f'Datum: {appointment.date.strftime("%d.%m.%Y")}\n'
        f'Uhrzeit: {appointment.start_time.strftime("%H:%M")} – {appointment.end_time.strftime("%H:%M")}\n'
        f'Anmerkungen: {appointment.notes or "–"}\n'
    )
    owner_email = getattr(settings, 'OWNER_EMAIL', '')
    if owner_email:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [owner_email], fail_silently=True)
