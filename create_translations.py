"""
Run once to generate locale/en/LC_MESSAGES/django.po + .mo
and locale/de/LC_MESSAGES/django.po + .mo
"""
import polib
from pathlib import Path

BASE = Path(__file__).parent

# All translatable strings: (German original, English translation)
TRANSLATIONS = [
    # Navbar / base
    ("Leistungen", "Services"),
    ("Über mich", "About me"),
    ("Kontakt", "Contact"),
    ("Jetzt buchen", "Book now"),
    ("Sprache", "Language"),
    ("Schönheit beginnt mit gepflegten Nägeln.", "Beauty starts with well-groomed nails."),
    ("Öffnungszeiten", "Opening hours"),
    ("Mo – Fr: 09:00 – 18:00 Uhr", "Mon – Fri: 09:00 – 18:00"),
    ("Sa: 09:00 – 14:00 Uhr", "Sat: 09:00 – 14:00"),
    ("So: geschlossen", "Sun: closed"),
    ("Nachricht senden", "Send message"),
    ("Alle Rechte vorbehalten.", "All rights reserved."),

    # Home page
    ("Startseite", "Home"),
    ("Willkommen im", "Welcome to the"),
    ("Deine Nägel.<br>Dein <span>Stil.</span>", "Your nails.<br>Your <span>style.</span>"),
    ("Professionelle Nagelpflege, Gel-Nägel und kreatives Nail Art – individuell und mit Leidenschaft.",
     "Professional nail care, gel nails and creative nail art – individual and with passion."),
    ("Termin buchen", "Book appointment"),
    ("Leistungen ansehen", "View services"),
    ("Was wir anbieten", "What we offer"),
    ("Unsere Leistungen", "Our services"),
    ("Von der klassischen Maniküre bis zum aufwendigen Nail Art – für jeden Geschmack das Richtige.",
     "From classic manicure to elaborate nail art – something for every taste."),
    ("Keine Leistungen gefunden.", "No services found."),
    ("Buchen", "Book"),
    ("Mit Herz und Leidenschaft", "With heart and passion"),
    ("Ich bin Inhaberin dieses Nail Studios und seit über 5 Jahren leidenschaftliche Nageltechnikerin. Für mich ist jeder Nagel ein kleines Kunstwerk.",
     "I am the owner of this nail studio and have been a passionate nail technician for over 5 years. For me, every nail is a small work of art."),
    ("Bei mir bist du in besten Händen – ich verwende ausschließlich hochwertige Produkte und lege größten Wert auf Hygiene und dein Wohlbefinden.",
     "You are in the best hands with me – I only use high-quality products and place the greatest value on hygiene and your well-being."),
    ("Termin vereinbaren", "Make an appointment"),
    ("Bereit für perfekte Nägel?", "Ready for perfect nails?"),
    ("Buche jetzt deinen Wunschtermin – schnell, einfach und kostenlos.",
     "Book your desired appointment now – quick, easy and free."),

    # Booking steps
    ("Leistung wählen", "Choose service"),
    ("Leistung", "Service"),
    ("Termin", "Appointment"),
    ("Bestätigung", "Confirmation"),
    ("Welche Leistung wünschst du?", "Which service would you like?"),

    # Calendar
    ("Datum & Uhrzeit wählen", "Choose date & time"),
    ("Datum wählen", "Choose date"),
    ("Zeigen", "Show"),
    ("Verfügbare Zeiten am", "Available times on"),
    ("An diesem Tag sind keine freien Termine verfügbar.", "No available appointments on this day."),
    ("Bitte wähle ein anderes Datum.", "Please choose a different date."),
    ("Zurück", "Back"),
    ("Weiter", "Continue"),
    ("Weiter…", "Continue…"),

    # Confirm
    ("Buchung bestätigen", "Confirm booking"),
    ("Zusammenfassung", "Summary"),
    ("Preis", "Price"),
    ("Datum", "Date"),
    ("Uhrzeit", "Time"),
    ("Uhr", ""),
    ("Deine Daten", "Your details"),
    ("Buchung wird gespeichert…", "Saving booking…"),
    ("Jetzt verbindlich buchen", "Book now"),

    # Success
    ("Buchung bestätigt!", "Booking confirmed!"),
    ("Hallo", "Hello"),
    ("dein Termin wurde erfolgreich gebucht. Eine Bestätigung wurde an",
     "your appointment has been successfully booked. A confirmation was sent to"),
    ("gesendet.", "sent."),
    ("Zurück zur Startseite", "Back to home"),

    # Contact
    ("Schreib uns", "Write to us"),
    ("Du hast Fragen oder Sonderwünsche? Schreib mir einfach eine Nachricht!",
     "Do you have questions or special requests? Just send me a message!"),

    # Forms (from forms.py gettext_lazy)
    ("Name", "Name"),
    ("E-Mail", "Email"),
    ("Telefon", "Phone"),
    ("Anmerkungen", "Notes"),
    ("Vor- und Nachname", "First and last name"),
    ("Optionale Hinweise...", "Optional notes..."),
    ("Nachricht", "Message"),

    # Booking form errors
    ("Dieser Termin wurde leider zwischenzeitlich vergeben. Bitte wähle einen anderen.",
     "This appointment has unfortunately just been taken. Please choose another."),
    ("Deine Nachricht wurde gesendet. Wir melden uns bald!",
     "Your message has been sent. We will get back to you soon!"),

    # Email subject/body (from emails.py)
    ("Buchungsbestätigung – Nail Studio", "Booking confirmation – Nail Studio"),
]


def make_po(lang, translations):
    po = polib.POFile()
    po.metadata = {
        'Content-Type': 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding': '8bit',
        'Language': lang,
    }
    for de, en in translations:
        entry = polib.POEntry(
            msgid=de,
            msgstr=en if lang == 'en' else de,  # DE is identity (msgid == msgstr)
        )
        po.append(entry)
    return po


for lang in ('en', 'de'):
    path = BASE / 'locale' / lang / 'LC_MESSAGES'
    path.mkdir(parents=True, exist_ok=True)
    po = make_po(lang, TRANSLATIONS)
    po_path = path / 'django.po'
    mo_path = path / 'django.mo'
    po.save(str(po_path))
    po.save_as_mofile(str(mo_path))
    print(f"[{lang}] Written {po_path} and {mo_path} ({len(po)} entries)")

print("Done.")
