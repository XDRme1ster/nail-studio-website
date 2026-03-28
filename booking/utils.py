from datetime import datetime, timedelta
from .models import WorkingHours, Appointment


def get_available_slots(date, service):
    """Return list of available (start_time, end_time) tuples for a given date and service."""
    weekday = date.weekday()
    try:
        hours = WorkingHours.objects.get(weekday=weekday)
    except WorkingHours.DoesNotExist:
        return []

    if not hours.is_open:
        return []

    duration = timedelta(minutes=service.duration_minutes)
    slots = []
    current = datetime.combine(date, hours.start_time)
    end_of_day = datetime.combine(date, hours.end_time)

    while current + duration <= end_of_day:
        slots.append((current.time(), (current + duration).time()))
        current += duration

    # Remove slots that overlap with existing appointments
    existing = Appointment.objects.filter(date=date).exclude(status='cancelled')
    available = []
    for start, end in slots:
        conflict = any(
            appt.start_time < end and appt.end_time > start
            for appt in existing
        )
        if not conflict:
            available.append((start, end))

    return available
