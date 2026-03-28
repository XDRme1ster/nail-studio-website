from django.contrib import admin
from .models import Service, WorkingHours, Appointment, ContactMessage


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name_de', 'name_en', 'duration_minutes', 'price', 'is_active')
    list_editable = ('is_active',)


@admin.register(WorkingHours)
class WorkingHoursAdmin(admin.ModelAdmin):
    list_display = ('get_weekday_display', 'start_time', 'end_time', 'is_open')
    list_editable = ('start_time', 'end_time', 'is_open')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('date', 'start_time', 'end_time', 'customer_name', 'customer_phone', 'service', 'status')
    list_filter = ('status', 'date', 'service')
    search_fields = ('customer_name', 'customer_email', 'customer_phone')
    date_hierarchy = 'date'
    list_editable = ('status',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'sent_at', 'is_read')
    list_filter = ('is_read',)
    actions = ['mark_as_read']

    @admin.action(description='Als gelesen markieren')
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
