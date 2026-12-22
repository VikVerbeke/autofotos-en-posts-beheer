# Maakt CSV-rapporten van de foto's en posts.

import csv
from datetime import datetime

from config import RAPPORT_MAP
from service_layer import foto_service, post_service
from service_layer.foto_service import DATUM_FORMAAT

# Kolomhoofdingen voor de fotorapporten
FOTO_KOLOMMEN = ["id", "bestandsnaam", "locatie", "automodel", "beschrijving",
                 "datum gemaakt", "watermerkversie", "aantal posts",
                 "insta-bestandsnaam", "wm-bestandsnaam"]

# Kolomhoofdingen voor het postrapport
POST_KOLOMMEN = ["id", "datum gepubliceerd", "likes", "aantal foto's",
                 "foto-id's", "bestandsnamen"]


def _maak_bestandspad(naam):
    # Maakt de rapportmap aan indien nodig en geeft een uniek pad terug,
    RAPPORT_MAP.mkdir(parents=True, exist_ok=True)
    tijdstip = datetime.now().strftime("%Y%m%d_%H%M%S")
    return RAPPORT_MAP / f"{naam}_{tijdstip}.csv"


def _schrijf_csv(naam, kolommen, rijen):
    # Schrijft de kolomhoofdingen en de rijen naar een nieuw CSV-bestand.
    # Geeft het pad van het bestand terug.
    pad = _maak_bestandspad(naam)
    with open(pad, "w", newline="") as bestand:
        writer = csv.writer(bestand, delimiter=";")
        writer.writerow(kolommen)
        writer.writerows(rijen)
    return pad


def _foto_naar_rij(foto):
    # Zet een Foto om naar een lijst waarden, in dezelfde volgorde als FOTO_KOLOMMEN.
    return [
        foto.id,
        foto.bestandsnaam,
        foto.locatie,
        foto.automodel,
        foto.beschrijving,
        foto.datum_gemaakt.strftime(DATUM_FORMAAT),
        "ja" if foto.watermerk_versie else "nee",
        foto.aantal_posts,
        foto.insta_bestandsnaam(),
        foto.wm_bestandsnaam() or "",  # geen WM-versie: leeg vakje, zoals afgesproken
    ]


def _post_naar_rij(post):
    # Zet een Post om naar een lijst waarden, in dezelfde volgorde als POST_KOLOMMEN.
    fotos = post.get_fotos()
    return [
        post.get_id(),
        post.get_datum_gepubliceerd().strftime(DATUM_FORMAAT),
        post.get_likes(),
        post.aantal_fotos(),
        ", ".join([str(foto.id) for foto in fotos]),
        ", ".join([foto.insta_bestandsnaam() for foto in fotos]),
    ]


def rapport_niet_gepubliceerde_fotos():
    # Maakt een rapport van alle foto's die nog in geen enkele post zitten.
    # Geeft (pad, aantal rijen) terug.
    fotos = foto_service.niet_gepubliceerde_fotos()
    if not fotos:
        raise ValueError("Alle foto's zijn al gepubliceerd: er is niets om te rapporteren.")
    rijen = [_foto_naar_rij(foto) for foto in fotos]
    return _schrijf_csv("niet_gepubliceerde_fotos", FOTO_KOLOMMEN, rijen), len(rijen)


def rapport_alle_fotos():
    # Maakt een rapport van alle foto's. Geeft (pad, aantal rijen) terug.
    fotos = foto_service.alle_fotos()
    if not fotos:
        raise ValueError("Er zijn nog geen foto's om te rapporteren.")
    rijen = [_foto_naar_rij(foto) for foto in fotos]
    return _schrijf_csv("alle_fotos", FOTO_KOLOMMEN, rijen), len(rijen)


def rapport_posts():
    # Maakt een rapport van alle posts met hun foto's. Geeft (pad, aantal rijen) terug.
    posts = post_service.alle_posts()
    if not posts:
        raise ValueError("Er zijn nog geen posts om te rapporteren.")
    rijen = [_post_naar_rij(post) for post in posts]
    return _schrijf_csv("posts", POST_KOLOMMEN, rijen), len(rijen)