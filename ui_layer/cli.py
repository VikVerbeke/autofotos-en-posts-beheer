# Bestand voor terminalinterface

from service_layer import foto_service, post_service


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
    print("Tip: gebruik 'Foto zoeken' of 'Alle foto's tonen' in het menu om de id's van je foto's op te zoeken.")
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

    # Submenu: blijft terugkomen tot de gebruiker 'h' kiest
    while True:
        print()
        toon_post(post)
        print("t. Foto toevoegen aan deze post")
        print("v. Foto verwijderen uit deze post")
        print("h. Terug naar hoofdmenu")
        keuze = input("Keuze: ").strip().lower()

        try:
            if keuze == "t":
                post_service.voeg_foto_toe_aan_post(post, input("Id van de foto: "))
                print("==> Foto toegevoegd.")
            elif keuze == "v":
                post_service.verwijder_foto_uit_post(post, input("Id van de foto: "))
                print("==> Foto verwijderd uit de post.")
            elif keuze == "h":
                break
            else:
                print("==> Ongeldige keuze, probeer opnieuw.")
        except ValueError as fout:
            print(f"==> Fout: {fout}")


# Het menu zelf

def toon_menu():
    print("\n" + "=" * 35)
    print("  Autofoto's en posts beheer")
    print("=" * 35)
    print("Mogelijkheden:")
    print("1. Foto toevoegen")
    print("2. Foto zoeken")
    print("3. Foto wijzigen")
    print("4. Alle foto's tonen")
    print("5. Post toevoegen")
    print("6. Likes van een post bijwerken")
    print("7. Foto's in een post beheren")
    print("8. Alle posts tonen")
    print("9. Niet-gepubliceerde foto's tonen")
    print("0. Stoppen")


def start():
    # Hoofdlus van het programma: blijft het menu tonen tot de gebruiker stopt.
    while True:
        toon_menu()
        keuze = input("Keuze: ").strip()
        if keuze == "1":
            foto_toevoegen()
        elif keuze == "2":
            foto_zoeken()
        elif keuze == "3":
            foto_wijzigen()
        elif keuze == "4":
            fotos_tonen()
        elif keuze == "5":
            post_toevoegen()
        elif keuze == "6":
            likes_bijwerken()
        elif keuze == "7":
            fotos_in_post_beheren()
        elif keuze == "8": 
            posts_tonen()
        elif keuze == "9":
            niet_gepubliceerde_fotos_tonen()
        elif keuze == "0":
            print("==> Tot ziens!")
            break
        else:
            print("==> Ongeldige keuze, probeer opnieuw.")