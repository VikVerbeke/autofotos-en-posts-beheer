# De database wordt aangemaakt op de locatie uit DATABASE_PAD in het .env-bestand.

from config import DATABASE_PAD
from data_layer.database import maak_tabellen
from service_layer import foto_service, post_service

VOORBEELD_FOTOS = [
    ("ZGP_0646 - Koenigsegg Agera R", "ZGP", "Koenigsegg",
     "10/11/2026", "Sfeershot van blauwe Koenigsegg Agera R tijdens de ZGP", True),
    ("CADY_1084 - Ferrari 275 GTB", "CADY", "Ferrari 275 GTB",
     "18/11/2026", "Overzichtsshot van een Ferrari 275 GTB uit 1965 in de kleur 'Verde Pino'", False),
    ("CADY_1069-512 TR achterkant", "CADY", "Ferrari 512 TR",
     "18/11/2026", "achterkant", True),
    ("SPA_8941 - Ferrari 488 Pista Front 3-4", "SPA", "Ferrari 488 Pista",
     "15/08/2026", "3/4 aanzichtsshot van een Ferrari 488 Pista tijdens de D'Ieteren Summer Rallye", True),
    ("APS_8662 - Robin BMW rechtsvoor", "APSC: Chapter One", "BMW E30",
     "09/08/2026", "BMW E30 van @e30_97robin997", True),
    ("APS_8569 - lilfiestaamk3 stuur - VERT BW", "APSC: Chapter One", "Ford Fiesta MK3",
     "09/08/2026", "Close up shot van het stuur van een getunede Ford Fiesta MK3", False),
    ("LAY_6643 - BMW 730i achterkant", "Lay Low no.13", "BMW 730i",
     "03/05/2026", "Meeting op terrein VIVES Kortrijk", True),
    ("RAL_9924 - Enzo Ide", "Omloop Van Vlaanderen", "Toyota GR Yaris Rally2",
     "05/09/2026", "Enzo Ide fly by", False),
    ("DSC_7982 - Stratos rechtsonderaan", "Rally Van Ieper 2026", "Lancia Stratos",
     "27/06/2026", "Sfeershot van een Lancia Stratos voor de Menenpoort", False),
]

VOORBEELD_POSTS = [
    ("10/05/2026", "198", ["LAY_6643 - BMW 730i achterkant"]),
    ("02/07/2026", "421", ["DSC_7982 - Stratos rechtsonderaan"]),
    ("14/08/2026", "276", ["APS_8662 - Robin BMW rechtsvoor",
                           "APS_8569 - lilfiestaamk3 stuur - VERT BW"]),
    ("20/08/2026", "603", ["SPA_8941 - Ferrari 488 Pista Front 3-4"]),
    ("22/11/2026", "345", ["CADY_1084 - Ferrari 275 GTB",
                           "CADY_1069-512 TR achterkant"]),
    ("12/12/2026", "", ["SPA_8941 - Ferrari 488 Pista Front 3-4",
                        "CADY_1084 - Ferrari 275 GTB"]),
]

# Alle foto's zijn door mij, Vik Verbeke, gemaakt en bewerkt.
# © Vik Verbeke


def main():
    maak_tabellen()

    # Controle of DB leeg is of niet.
    if foto_service.alle_fotos() or post_service.alle_posts():
        print("De database bevat al gegevens. Er werd niets toegevoegd.")
        print(f"Database: {DATABASE_PAD}")
        print("Kies in .env een ander DATABASE_PAD of verwijder eerst de bestaande database.")
        return

    ids = {}
    for bestandsnaam, locatie, automodel, datum, beschrijving, watermerk in VOORBEELD_FOTOS:
        foto = foto_service.voeg_foto_toe(bestandsnaam, locatie, automodel,
                                          datum, beschrijving, watermerk)
        ids[bestandsnaam] = foto.id

    for datum, likes, bestandsnamen in VOORBEELD_POSTS:
        foto_ids = ", ".join([str(ids[naam]) for naam in bestandsnamen])
        post_service.voeg_post_toe(datum, likes, foto_ids)

    print(f"{len(VOORBEELD_FOTOS)} foto's en {len(VOORBEELD_POSTS)} posts toegevoegd.")
    print(f"Database: {DATABASE_PAD}")


if __name__ == "__main__":
    main()