from django import forms
from django.utils.translation import gettext_lazy as _


class BookingForm(forms.Form):
    customer_name = forms.CharField(
        max_length=100,
        label=_('Name'),
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Vor- und Nachname')}),
    )
    customer_email = forms.EmailField(
        label=_('E-Mail'),
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'name@beispiel.de'}),
    )
    customer_phone = forms.CharField(
        max_length=30,
        label=_('Telefon'),
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+49 123 456789'}),
    )
    notes = forms.CharField(
        required=False,
        label=_('Anmerkungen'),
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': _('Optionale Hinweise...')}),
    )


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label=_('Name'),
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    email = forms.EmailField(
        label=_('E-Mail'),
        widget=forms.EmailInput(attrs={'class': 'form-control'}),
    )
    message = forms.CharField(
        label=_('Nachricht'),
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
    )
