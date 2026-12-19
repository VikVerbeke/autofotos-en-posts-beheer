# Logica rond foto's => controle van de invoer en omzetting naar de juiste types.

from datetime import date, datetime

from data_layer import foto_repository
from domain import Foto

# Datumformaat waarin de gebruiker datums intypt, in variabele voor het sneller programmeren
DATUM_FORMAAT = "%d/%m/%Y"


def tekst_naar_datum(tekst):
    try:
        return datetime.strptime(tekst.strip(), DATUM_FORMAAT).date()
    except ValueError:
        raise ValueError("==> Ongeldige datum. Gebruik het formaat dd/mm/jjjj, bv. 02/11/2026.")


def voeg_foto_toe(bestandsnaam, locatie, automodel, datum_tekst,
                  beschrijving, watermerk_versie):
    # Controle van invoer, Foto-object aanmaken en opslaan.
    # Geeft de opgeslagen foto terug OFgooit een ValueError met uitleg.
    bestandsnaam = bestandsnaam.strip()
    locatie = locatie.strip()
    automodel = automodel.strip()
    beschrijving = beschrijving.strip()

    if not bestandsnaam or not locatie or not automodel: # Controle op lege invoer
        raise ValueError("==> Bestandsnaam, locatie en automodel zijn verplicht.")

    datum = tekst_naar_datum(datum_tekst)
    if datum > date.today():
        raise ValueError("==> De datum kan niet in de toekomst liggen.")

    if foto_repository.bestaat_bestandsnaam(bestandsnaam):
        raise ValueError(f"==> Er bestaat al een foto met bestandsnaam '{bestandsnaam}'.")

    foto = Foto(bestandsnaam, locatie, automodel, datum, beschrijving, watermerk_versie)
    foto.id = foto_repository.voeg_toe(foto)
    return foto


def alle_fotos():
    return foto_repository.haal_alle_op()

def zoek_fotos(zoekterm):
    # Lege zoekterm is niet toegestaan.
    zoekterm = zoekterm.strip()
    if not zoekterm:
        raise ValueError("Geef een zoekterm in.")
    return foto_repository.zoek(zoekterm)