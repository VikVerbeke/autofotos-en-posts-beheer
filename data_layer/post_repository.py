# Databasetoegang voor posts
# Enkel deze laag maakt connectie met de data(base)

import sqlite3
from datetime import date

from data_layer import foto_repository
from data_layer.database import maak_connectie
from domain import Post


def _rij_naar_post(rij): # Gelijkaardige functie als bij foto_repository
    # Zet een rij (id, datum, likes) uit de tabel post om naar een Post-object, met zijn foto's.
    post_id, datum_tekst, likes = rij
    fotos = foto_repository.haal_op_post(post_id)
    return Post(date.fromisoformat(datum_tekst), likes, fotos, post_id)

def voeg_toe(post):
    # Slaat een nieuwe post op, samen met de koppelingen naar haar foto's.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()

        # De post zelf opslaan
        cursor.execute(
            "INSERT INTO post (datum_gepubliceerd, likes) VALUES (?, ?)",
            (post.get_datum_gepubliceerd().isoformat(), post.get_likes()),
        )
        post_id = cursor.lastrowid

        # Voor elke foto een rij in de koppeltabel
        for foto in post.get_fotos():
            cursor.execute(
                "INSERT INTO foto_in_post (post_id, foto_id) VALUES (?, ?)",
                (post_id, foto.id),
            )

        # Pas als de bovenste 2 gelukt zijn, alles in één keer bewaren
        connectie.commit()
        return post_id
    except sqlite3.Error:
        # Loopback voor als er toch iets misgaat
        connectie.rollback()
        raise
    finally:
        connectie.close()

def haal_alle_op():
    # Geeft alle posts terug (nieuwste eerst), elk met hun foto's.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute("""
            SELECT id, datum_gepubliceerd, likes
            FROM post
            ORDER BY datum_gepubliceerd DESC, id DESC
        """)
        rijen = cursor.fetchall()
    finally:
        connectie.close()

    # Connectie is al dicht: elke rij omzetten naar een Post (met zijn foto's)
    return [_rij_naar_post(rij) for rij in rijen]

def haal_op_id(post_id):
    # Geeft de post met dit id terug (met zijn foto's), of None als ze niet bestaat.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute("SELECT id, datum_gepubliceerd, likes FROM post WHERE id = ?",
                       (post_id,))
        rij = cursor.fetchone()
    finally:
        connectie.close()
    return _rij_naar_post(rij) if rij else None


def wijzig_likes(post):
    # Slaat het (nieuwe) aantal likes van een post op.
    connectie = maak_connectie()
    try:
        connectie.execute("UPDATE post SET likes = ? WHERE id = ?",
                          (post.get_likes(), post.get_id()))
        connectie.commit()
    finally:
        connectie.close()

def koppel_foto(post_id, foto_id): # Om foto's achteraf aan een post toe te voegen
    # Voegt een foto toe aan een post (nieuwe rij in de koppeltabel).
    connectie = maak_connectie()
    try:
        connectie.execute("INSERT INTO foto_in_post (post_id, foto_id) VALUES (?, ?)",
                          (post_id, foto_id))
        connectie.commit()
    finally:
        connectie.close()


def ontkoppel_foto(post_id, foto_id):
    # Haalt een foto uit een post. De foto zelf blijft bestaan, enkel de koppeling verdwijnt.
    connectie = maak_connectie()
    try:
        connectie.execute("DELETE FROM foto_in_post WHERE post_id = ? AND foto_id = ?",
                          (post_id, foto_id))
        connectie.commit()
    finally:
        connectie.close()