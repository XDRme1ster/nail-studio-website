from django.db import models


class Service(models.Model):
    name_de = models.CharField(max_length=100)
    name_en = models.CharField(max_length=100)
    description_de = models.TextField(blank=True)
    description_en = models.TextField(blank=True)
    duration_minutes = models.IntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    photo = models.ImageField(upload_to='services/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['price']

    def __str__(self):
        return self.name_de


class WorkingHours(models.Model):
    WEEKDAYS = [
        (0, 'Montag / Monday'),
        (1, 'Dienstag / Tuesday'),
        (2, 'Mittwoch / Wednesday'),
        (3, 'Donnerstag / Thursday'),
        (4, 'Freitag / Friday'),
        (5, 'Samstag / Saturday'),
        (6, 'Sonntag / Sunday'),
    ]
    weekday = models.IntegerField(choices=WEEKDAYS, unique=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_open = models.BooleanField(default=True)

    class Meta:
        ordering = ['weekday']

    def __str__(self):
        status = 'offen' if self.is_open else 'geschlossen'
        return f"{self.get_weekday_display()} ({status})"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ausstehend'),
        ('confirmed', 'Bestätigt'),
        ('cancelled', 'Storniert'),
    ]
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=30)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'start_time']

    def __str__(self):
        return f"{self.date} {self.start_time} – {self.customer_name} ({self.service.name_de})"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-sent_at']

    def __str__(self):
        return f"{self.name} – {self.sent_at.strftime('%d.%m.%Y %H:%M')}"
