# Logica rond posts => controle van de invoer en omzetting naar de juiste types.

from data_layer import foto_repository, post_repository
from domain import Post
from service_layer.foto_service import tekst_naar_datum


def tekst_naar_likes(tekst):
    # Zet de ingegeven tekst om naar een aantal likes. Lege invoer = 0 likes.
    tekst = tekst.strip()
    if tekst == "":
        return 0
    try:
        return int(tekst)
    except ValueError:
        raise ValueError("Het aantal likes moet een geheel getal zijn.")


def tekst_naar_foto_ids(tekst):
    # Zet bv. "1, 3 5" om naar de lijst [1, 3, 5].
    # Komma's worden eerst vervangen door spaties, daarna splitsen we op spaties.
    # Nodig voor functie voeg_post_toe
    delen = tekst.replace(",", " ").split()
    if not delen:
        raise ValueError("Geef minstens één foto-id in.")
    try:
        return [int(deel) for deel in delen]
    except ValueError:
        raise ValueError("Foto-id's moeten gehele getallen zijn, gescheiden door komma's of spaties.")


def voeg_post_toe(datum_tekst, likes_tekst, foto_ids_tekst):
    # Controleert de invoer, maakt een Post-object met zijn foto's en slaat het op.
    datum = tekst_naar_datum(datum_tekst)
    likes = tekst_naar_likes(likes_tekst)
    foto_ids = tekst_naar_foto_ids(foto_ids_tekst)

    # De klasse Post controleert zelf of de likes niet negatief zijn
    post = Post(datum, likes)

    for foto_id in foto_ids:
        foto = foto_repository.haal_op_id(foto_id)
        if foto is None:
            raise ValueError(f"Er bestaat geen foto met id {foto_id}.")
        if foto.datum_gemaakt > datum:
            raise ValueError(f"Foto {foto_id} is gemaakt na de publicatiedatum van de post.")
        post.voeg_foto_toe(foto)  # dubbele id's worden door de klasse genegeerd

    post.set_id(post_repository.voeg_toe(post))
    return post

def alle_posts():
    # Geeft alle posts terug, elk met hun foto's.
    return post_repository.haal_alle_op()

def tekst_naar_id(tekst):
    # Zet de ingegeven tekst om naar een id (geheel getal).
    try:
        return int(tekst.strip())
    except ValueError:
        raise ValueError("Een id moet een geheel getal zijn.")


def haal_post_op(id_tekst):
    # Haalt de post op met het ingegeven id.
    post_id = tekst_naar_id(id_tekst)
    post = post_repository.haal_op_id(post_id)
    if post is None:
        raise ValueError(f"Er bestaat geen post met id {post_id}.")
    return post


def wijzig_likes(post, likes_tekst):
    # Past het aantal likes aan. Lege invoer = huidige waarde behouden.
    if likes_tekst.strip() == "":
        return post
    likes = tekst_naar_likes(likes_tekst)
    post.set_likes(likes)  # de klasse Post weigert negatieve waarden
    post_repository.wijzig_likes(post)
    return post

def voeg_foto_toe_aan_post(post, foto_id_tekst):
    # Voegt een bestaande foto toe aan een bestaande post.
    foto_id = tekst_naar_id(foto_id_tekst)
    foto = foto_repository.haal_op_id(foto_id)
    if foto is None:
        raise ValueError(f"Er bestaat geen foto met id {foto_id}.")
    if post.bevat_foto(foto_id):
        raise ValueError(f"Foto {foto_id} zit al in deze post.")
    if foto.datum_gemaakt > post.get_datum_gepubliceerd():
        raise ValueError(f"Foto {foto_id} is gemaakt na de publicatiedatum van de post.")

    post_repository.koppel_foto(post.get_id(), foto_id)
    post.voeg_foto_toe(foto)


def verwijder_foto_uit_post(post, foto_id_tekst):
    # Haalt een foto uit een post. Een post moet wel minstens één foto houden.
    foto_id = tekst_naar_id(foto_id_tekst)
    if not post.bevat_foto(foto_id):
        raise ValueError(f"Foto {foto_id} zit niet in deze post.")
    if post.aantal_fotos() == 1:
        raise ValueError("Een post moet minstens één foto bevatten.")

    post_repository.ontkoppel_foto(post.get_id(), foto_id)
    post.verwijder_foto(foto_id)

