# Bestand voor terminalinterface

from service_layer import foto_service


def vraag_ja_nee(vraag):
    # Blijft vragen tot de gebruiker j/ja of n/nee antwoordt. Geeft True of False terug.
    while True:
        antwoord = input(f"{vraag} (j/n): ").strip().lower()
        if antwoord in ("j", "ja"):
            return True
        if antwoord in ("n", "nee"):
            return False
        print("==> Gelieve j of n te antwoorden.")


def toon_foto(foto):
    # Toont 1 foto met haar bestandsnamen en publicatiestatus.
    print(foto)
    if foto.beschrijving:
        print(f"    Beschrijving: {foto.beschrijving}")
    print(f"    Insta: {foto.insta_bestandsnaam()}")

    wm_naam = foto.wm_bestandsnaam()
    if wm_naam is None:
        print("    WM:    Er bestaat nog geen watermerkversie van deze foto.")
    else:
        print(f"    WM:    {wm_naam}")

    if foto.is_gepubliceerd():
        print(f"    Gepubliceerd: ja : ({foto.aantal_posts} post(s))")
    else:
        print("    Gepubliceerd: nee")


# Acties die een gebruiker kan uitvoeren.

def foto_toevoegen():
    print("\n--- Nieuwe foto toevoegen ---")
    print("Geef de basisnaam in, zonder ' - RAND.jpg' of ' - RAND - WM.jpg'.")
    bestandsnaam = input("Bestandsnaam: ")
    locatie = input("Locatie/event: ")
    automodel = input("Automodel (bv. Ferrari 512 TR): ")
    datum_tekst = input("Datum gemaakt (dd/mm/jjjj): ")
    beschrijving = input("Beschrijving (optioneel, Enter om over te slaan): ")
    watermerk = vraag_ja_nee("Bestaat er een watermerkversie?")

    try:
        foto = foto_service.voeg_foto_toe(bestandsnaam, locatie, automodel,
                                          datum_tekst, beschrijving, watermerk)
    except ValueError as fout:
        print(f"Fout: {fout}")
        return

    print(f"\n==> Foto toegevoegd met id {foto.id}.")


def fotos_tonen():
    print("\n--- Alle foto's ---")
    fotos = foto_service.alle_fotos()
    if not fotos:
        print("Er zijn nog geen foto's.")
        return
    for foto in fotos:
        toon_foto(foto)
    print(f"\nTotaal: {len(fotos)} foto('s)")
    
def foto_zoeken():
    print("\n--- Foto zoeken ---")
    print("Zoekt in bestandsnaam, locatie, automodel en beschrijving.")
    zoekterm = input("Zoekterm: ")
    print("")

    try:
        fotos = foto_service.zoek_fotos(zoekterm)
    except ValueError as fout:
        print(f"Fout: {fout}")
        return

    if not fotos:
        print(f"==> Geen foto's gevonden voor '{zoekterm.strip()}'.")
        return

    for foto in fotos:
        toon_foto(foto)
    print(f"\n==> {len(fotos)} foto('s) gevonden.")


# Het menu zelf

def toon_menu():
    print("\n" + "=" * 35)
    print("  Autofoto's en posts beheer")
    print("=" * 35)
    print("Mogelijkheden:")
    print("1. Foto toevoegen")
    print("2. Alle foto's tonen")
    print("3. Foto zoeken")
    print("0. Stoppen")


def start():
    # Hoofdlus van het programma: blijft het menu tonen tot de gebruiker stopt.
    while True:
        toon_menu()
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            foto_toevoegen()
        elif keuze == "2":
            fotos_tonen()
        elif keuze == "3":
            foto_zoeken()
        elif keuze == "0":
            print("==> Tot ziens!")
            break
        else:
            print("==> Ongeldige keuze, probeer opnieuw.")