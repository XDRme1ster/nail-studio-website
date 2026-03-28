from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('buchen/', views.book_service, name='book_service'),
    path('buchen/<int:service_id>/kalender/', views.book_calendar, name='book_calendar'),
    path('buchen/<int:service_id>/bestaetigen/', views.book_confirm, name='book_confirm'),
    path('buchen/erfolgreich/<int:pk>/', views.book_success, name='book_success'),
    path('kontakt/', views.contact, name='contact'),
]
