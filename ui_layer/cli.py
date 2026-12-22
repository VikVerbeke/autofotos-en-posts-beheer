# Bestand voor terminalinterface

from service_layer import foto_service, post_service, rapport_service


# Hulpfuncties
def vraag_ja_nee(vraag, standaard=None):
    # Blijft vragen tot de gebruiker j/ja of n/nee antwoordt. Geeft True of False terug.
    if standaard is None:
        keuzes = "j/n"
    elif standaard:
        keuzes = "J/n"
    else:
        keuzes = "j/N"

    while True:
        antwoord = input(f"{vraag} ({keuzes}): ").strip().lower()
        if antwoord == "" and standaard is not None:
            return standaard
        if antwoord in ("j", "ja"):
            return True
        if antwoord in ("n", "nee"):
            return False
        print("Gelieve j of n te antwoorden.")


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
        print(f"    Gepubliceerd: Ja ==> ({foto.aantal_posts} post(s))")
    else:
        print("    Gepubliceerd: Nee")

def toon_post(post):
    # Toont 1 post met de foto's die erin zitten.
    print(post)
    for foto in post.get_fotos():
        print(f"    - [{foto.id}] {foto.insta_bestandsnaam()}")
        
def toon_fotolijst(fotos, melding_als_leeg):
    # Toont een lijst foto's met het totaal, of een melding als de lijst leeg is.
    if not fotos:
        print(melding_als_leeg)
        return
    for foto in fotos:
        toon_foto(foto)
    print(f"\nTotaal: {len(fotos)} foto('s)")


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
        print(f"==> Fout: {fout}")
        return

    print(f"\n==> Foto toegevoegd met id {foto.id}.")


def fotos_tonen():
    print("\n--- Alle foto's ---")
    toon_fotolijst(foto_service.alle_fotos(), "Er zijn nog geen foto's.")
    
def niet_gepubliceerde_fotos_tonen():
    print("\n--- Niet-gepubliceerde foto's ---")
    toon_fotolijst(foto_service.niet_gepubliceerde_fotos(),
                   "Alle foto's zijn al gepubliceerd.")

def foto_zoeken():
    print("\n--- Foto zoeken ---")
    print("Zoekt in bestandsnaam, locatie, automodel en beschrijving.")
    zoekterm = input("Zoekterm: ")
    print("")

    try:
        fotos = foto_service.zoek_fotos(zoekterm)
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    if not fotos:
        print(f"==> Geen foto's gevonden voor '{zoekterm.strip()}'.")
        return

    for foto in fotos:
        toon_foto(foto)
    print(f"\n==> {len(fotos)} foto('s) gevonden.")

def foto_wijzigen():
    print("\n--- Foto wijzigen ---")
    try:
        foto = foto_service.haal_foto_op(input("Id van de foto: "))
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    toon_foto(foto)
    print("\nDruk Enter om de huidige waarde [tussen haakjes] te behouden.")

    huidige_datum = foto.datum_gemaakt.strftime(foto_service.DATUM_FORMAAT)
    bestandsnaam = input(f"Bestandsnaam [{foto.bestandsnaam}]: ")
    locatie = input(f"Locatie/event [{foto.locatie}]: ")
    automodel = input(f"Automodel [{foto.automodel}]: ")
    datum_tekst = input(f"Datum gemaakt [{huidige_datum}]: ")
    beschrijving = input(f"Beschrijving [{foto.beschrijving}] (typ - om leeg te maken): ")
    watermerk = vraag_ja_nee("Bestaat er een watermerkversie?",
                             standaard=foto.watermerk_versie)

    try:
        foto_service.wijzig_foto(foto, bestandsnaam, locatie, automodel,
                                 datum_tekst, beschrijving, watermerk)
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    print("\n==> Foto gewijzigd:")
    toon_foto(foto)

def post_toevoegen():
    print("\n--- Nieuwe post toevoegen ---")
    datum_tekst = input("Datum gepubliceerd (dd/mm/jjjj): ")
    likes_tekst = input("Aantal likes (Enter = 0): ")
    print("Tip: gebruik 'Foto zoeken' of 'Alle foto's tonen' in het menu Foto's om de id's van je foto's op te zoeken.")
    foto_ids_tekst = input("Id's van de foto's (bv. 1, 3): ")

    try:
        post = post_service.voeg_post_toe(datum_tekst, likes_tekst, foto_ids_tekst)
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    print(f"\nPost toegevoegd met id {post.get_id()}:")
    toon_post(post)
    
def posts_tonen():
    print("\n--- Alle posts ---")
    posts = post_service.alle_posts()
    if not posts:
        print("Er zijn nog geen posts.")
        return
    for post in posts:
        toon_post(post)
    print(f"\nTotaal: {len(posts)} post(s)")
    
def likes_bijwerken():
    print("\n--- Likes bijwerken ---")
    try:
        post = post_service.haal_post_op(input("Id van de post: "))
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    toon_post(post)
    likes_tekst = input(f"Nieuw aantal likes [{post.get_likes()}]: ")

    try:
        post_service.wijzig_likes(post, likes_tekst)
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    print("\nPost bijgewerkt:")
    toon_post(post)

def fotos_in_post_beheren():
    print("\n--- Foto's in een post beheren ---")
    try:
        post = post_service.haal_post_op(input("Id van de post: "))
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return

    # Submenu: blijft terugkomen tot de gebruiker 'k' (keuzemenu) kiest
    while True:
        print()
        toon_post(post)
        print("t. Foto toevoegen aan deze post")
        print("v. Foto verwijderen uit deze post")
        print("k. Terug naar keuzemenu Posts")
        keuze = input("Keuze: ").strip().lower()

        try:
            if keuze == "t":
                post_service.voeg_foto_toe_aan_post(post, input("Id van de foto: "))
                print("==> Foto toegevoegd.")
            elif keuze == "v":
                post_service.verwijder_foto_uit_post(post, input("Id van de foto: "))
                print("==> Foto verwijderd uit de post.")
            elif keuze == "k":
                break
            else:
                print("==> Ongeldige keuze, probeer opnieuw.")
        except ValueError as fout:
            print(f"==> Fout: {fout}")

def rapport_maken(rapportfunctie):
    # Voert een rapportfunctie uit de servicelaag uit en toont waar het rapport opgeslagen is.
    print("\n--- Rapport maken ---")
    try:
        pad, aantal = rapportfunctie()
    except ValueError as fout:
        print(f"==> Fout: {fout}")
        return
    except PermissionError as fout:
        print(f"==> Geen toestemming om het rapport op te slaan: {fout}")
        return

    print(f"==> Rapport met {aantal} rij(en) opgeslagen in:")
    print(f"    {pad}")

def rapport_niet_gepubliceerd_maken():
    rapport_maken(rapport_service.rapport_niet_gepubliceerde_fotos)


def rapport_alle_fotos_maken():
    rapport_maken(rapport_service.rapport_alle_fotos)


def rapport_posts_maken():
    rapport_maken(rapport_service.rapport_posts)

# Het menu zelf

def pauze():
    # Wacht tot de gebruiker op Enter drukt, zodat de uitvoer niet meteen wegscrolt.
    input("\nDruk op Enter om verder te gaan...")


def toon_keuzemenu(titel, opties, terug_toets, terug_tekst, pauze_na_actie):
    # Algemeen menu: toont de opties, voert de gekozen actie uit
    while True:
        print("\n" + "=" * 35)
        print(f"  {titel}")
        print("=" * 35)
        print("Mogelijkheden:")
        for toets, (omschrijving, _) in opties.items():
            print(f"{toets}. {omschrijving}")
        print(f"{terug_toets}. {terug_tekst}")

        keuze = input("Keuze: ").strip().lower()
        if keuze == terug_toets:
            return
        if keuze in opties:
            _, actie = opties[keuze]
            actie()  # de functie uit de dictionary uitvoeren
            if pauze_na_actie:
                pauze()
        else:
            print("==> Ongeldige keuze, probeer opnieuw.")


def foto_menu():
    opties = {
        "1": ("Foto toevoegen", foto_toevoegen),
        "2": ("Foto zoeken", foto_zoeken),
        "3": ("Foto wijzigen", foto_wijzigen),
        "4": ("Alle foto's tonen", fotos_tonen),
        "5": ("Niet-gepubliceerde foto's tonen", niet_gepubliceerde_fotos_tonen),
    }
    toon_keuzemenu("Foto's", opties, "h", "Terug naar hoofdmenu", pauze_na_actie=True)


def post_menu():
    opties = {
        "1": ("Post toevoegen", post_toevoegen),
        "2": ("Likes van een post bijwerken", likes_bijwerken),
        "3": ("Foto's in een post beheren", fotos_in_post_beheren),
        "4": ("Alle posts tonen", posts_tonen),
    }
    toon_keuzemenu("Posts", opties, "h",  "Terug naar hoofdmenu", pauze_na_actie=True)


def rapport_menu():
    opties = {
        "1": ("Niet-gepubliceerde foto's (CSV)", rapport_niet_gepubliceerd_maken),
        "2": ("Alle foto's (CSV)", rapport_alle_fotos_maken),
        "3": ("Posts (CSV)", rapport_posts_maken),
    }
    toon_keuzemenu("Rapporten", opties, "h", "Terug naar hoofdmenu", pauze_na_actie=True)


def start():
    # Hoofdmenu: elke keuze opent een submenu.
    opties = {
        "1": ("Foto's", foto_menu),
        "2": ("Posts", post_menu),
        "3": ("Rapporten", rapport_menu),
    }
    toon_keuzemenu("Autofoto's en posts beheer", opties, "0",  "Stoppen", pauze_na_actie=False)
    print("==> Tot ziens!")