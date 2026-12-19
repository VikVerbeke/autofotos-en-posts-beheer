# Databasetoegang voor posts
# Enkel deze laag maakt connectie met de data(base)

import sqlite3
from datetime import date

from data_layer import foto_repository
from data_layer.database import maak_connectie
from domain import Post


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

    posts = []
    for post_id, datum_tekst, likes in rijen:
        fotos = foto_repository.haal_op_post(post_id)
        posts.append(Post(date.fromisoformat(datum_tekst), likes, fotos, post_id))
    return posts