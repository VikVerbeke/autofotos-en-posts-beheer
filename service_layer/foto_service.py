# Logica rond foto's => controle van de invoer en omzetting naar de juiste types.

from datetime import date, datetime

from data_layer import foto_repository
from domain import Foto

# Datumformaat waarin de gebruiker datums intypt, in variabele voor het sneller programmeren
DATUM_FORMAAT = "%d/%m/%Y"


def tekst_naar_datum(tekst):
    try:
        datum = datetime.strptime(tekst.strip(), DATUM_FORMAAT).date()
    except ValueError:
        raise ValueError("Ongeldige datum. Gebruik het formaat dd/mm/jjjj, bv. 02/11/2026.")
    if datum > date.today():
        raise ValueError("De datum kan niet in de toekomst liggen.")
    return datum


def voeg_foto_toe(bestandsnaam, locatie, automodel, datum_tekst,
                  beschrijving, watermerk_versie):
    # Controle van invoer, Foto-object aanmaken en opslaan.
    # Geeft de opgeslagen foto terug OFgooit een ValueError met uitleg.
    bestandsnaam = bestandsnaam.strip()
    locatie = locatie.strip()
    automodel = automodel.strip()
    beschrijving = beschrijving.strip()

    if not bestandsnaam or not locatie or not automodel: # Controle op lege invoer
        raise ValueError("Bestandsnaam, locatie en automodel zijn verplicht.")

    datum = tekst_naar_datum(datum_tekst)

    if foto_repository.bestaat_bestandsnaam(bestandsnaam):
        raise ValueError(f"Er bestaat al een foto met bestandsnaam '{bestandsnaam}'.")

    foto = Foto(bestandsnaam, locatie, automodel, datum, beschrijving, watermerk_versie)
    foto.id = foto_repository.voeg_toe(foto)
    return foto


def alle_fotos():
    return foto_repository.haal_alle_op()

def zoek_fotos(zoekterm):
    # Een lege zoekterm is niet toegestaan.
    zoekterm = zoekterm.strip()
    if not zoekterm:
        raise ValueError("Geef een zoekterm in.")
    return foto_repository.zoek(zoekterm)

def haal_foto_op(id_tekst):
    # Zet de ingegeven tekst om naar een id en haalt de foto met dat id op.
    try:
        foto_id = int(id_tekst.strip())
    except ValueError:
        raise ValueError(" Het id moet een geheel getal zijn.")

    foto = foto_repository.haal_op_id(foto_id)
    if foto is None:
        raise ValueError(f"Er bestaat geen foto met id {foto_id}.")
    return foto


def wijzig_foto(foto, bestandsnaam, locatie, automodel, datum_tekst,
                beschrijving, watermerk_versie):
    # Past een foto aan en slaat ze op.
    # Lege invoer = huidige waarde behouden.

    nieuwe_bestandsnaam = bestandsnaam.strip() or foto.bestandsnaam
    nieuwe_locatie = locatie.strip() or foto.locatie
    nieuw_automodel = automodel.strip() or foto.automodel

    if datum_tekst.strip():
        nieuwe_datum = tekst_naar_datum(datum_tekst)
    else:
        nieuwe_datum = foto.datum_gemaakt

    beschrijving = beschrijving.strip()
    if beschrijving == "-":
        nieuwe_beschrijving = ""
    elif beschrijving:
        nieuwe_beschrijving = beschrijving
    else:
        nieuwe_beschrijving = foto.beschrijving

    # Controle: een andere bestandsnaam mag niet al in gebruik zijn
    if (nieuwe_bestandsnaam != foto.bestandsnaam
            and foto_repository.bestaat_bestandsnaam(nieuwe_bestandsnaam)):
        raise ValueError(f"Er bestaat al een foto met bestandsnaam '{nieuwe_bestandsnaam}'.")

    # Als alles in orde is, wordt het object aangepast en opgeslagen
    foto.bestandsnaam = nieuwe_bestandsnaam
    foto.locatie = nieuwe_locatie
    foto.automodel = nieuw_automodel
    foto.datum_gemaakt = nieuwe_datum
    foto.beschrijving = nieuwe_beschrijving
    foto.watermerk_versie = watermerk_versie

    foto_repository.wijzig(foto)
    return foto

def niet_gepubliceerde_fotos():
    # Geeft alle foto's terug die nog in geen enkele post zitten.
    return foto_repository.haal_niet_gepubliceerde_op()