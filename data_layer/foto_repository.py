# Databasetoegang voor foto's
# Enkel deze laag maakt connectie met de data(base)

from datetime import date

from data_layer.database import maak_connectie
from domain import Foto

# Basisquery om foto's op te halen, samen met het aantal posts waarin ze zitten.
FOTO_SELECT = """
    SELECT f.id, f.bestandsnaam, f.locatie, f.automodel, f.beschrijving,
           f.datum_gemaakt, f.watermerk_versie, COUNT(fp.post_id)
    FROM foto f
    LEFT JOIN foto_in_post fp ON fp.foto_id = f.id
"""


def _rij_naar_foto(rij):
    # Zet een rij uit de database om naar een Foto-object.
    # Functie is enkel bedoeld voor intern gebruik 
    (foto_id, bestandsnaam, locatie, automodel, beschrijving,
     datum_tekst, watermerk, aantal_posts) = rij
    return Foto(
        bestandsnaam=bestandsnaam,
        locatie=locatie,
        automodel=automodel,
        datum_gemaakt=date.fromisoformat(datum_tekst),  # "2026-11-02" -> date-object
        beschrijving=beschrijving or "",                # None uit de database -> lege tekst
        watermerk_versie=bool(watermerk),               # 0/1 -> False/True
        aantal_posts=aantal_posts,
        id=foto_id,
    )


def voeg_toe(foto):
    # Slaat een nieuwe foto op en geeft het id terug dat SQLite eraan gaf.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(
            """
            INSERT INTO foto (bestandsnaam, locatie, automodel, beschrijving,
                              datum_gemaakt, watermerk_versie)
            VALUES (?, ?, ?, ?, ?, ?)
            """, # ? = bescherming tegen SQL-injectie
            (foto.bestandsnaam, foto.locatie, foto.automodel, foto.beschrijving,
             foto.datum_gemaakt.isoformat(), int(foto.watermerk_versie)),
        )
        connectie.commit()       # zonder commit wordt niets bewaard
        return cursor.lastrowid  # id van de rij die net werd toegevoegd
    finally:
        connectie.close()


def bestaat_bestandsnaam(bestandsnaam): # => Gebruikt in foto_service.py
    # Geeft True als er al een foto met deze bestandsnaam in de database zit.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute("SELECT 1 FROM foto WHERE bestandsnaam = ?", (bestandsnaam,))
        return cursor.fetchone() is not None
    finally:
        connectie.close()


def haal_alle_op():
    # Geeft een lijst van alle foto's terug, nieuwste eerst.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(FOTO_SELECT + """
            GROUP BY f.id
            ORDER BY f.datum_gemaakt DESC, f.bestandsnaam
        """)
        return [_rij_naar_foto(rij) for rij in cursor.fetchall()]
    finally:
        connectie.close()
        
def zoek(zoekterm):
    # Zoekt foto's waarvan bestandsnaam, locatie, automodel of beschrijving de zoekterm bevat.
    patroon = f"%{zoekterm}%"
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(FOTO_SELECT + """
            WHERE f.bestandsnaam LIKE ?
               OR f.locatie      LIKE ?
               OR f.automodel    LIKE ?
               OR f.beschrijving LIKE ?
            GROUP BY f.id
            ORDER BY f.datum_gemaakt DESC, f.bestandsnaam
        """, (patroon, patroon, patroon, patroon))
        return [_rij_naar_foto(rij) for rij in cursor.fetchall()]
    finally:
        connectie.close()

def haal_op_id(foto_id):
    # Geeft de foto met dit id terug, of None als ze niet bestaat.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(FOTO_SELECT + """
            WHERE f.id = ?
            GROUP BY f.id
        """, (foto_id,))
        rij = cursor.fetchone()
        return _rij_naar_foto(rij) if rij else None
    finally:
        connectie.close()


def wijzig(foto):
    # Slaat de (gewijzigde) gegevens van een bestaande foto op.
    connectie = maak_connectie()
    try:
        connectie.execute(
            """
            UPDATE foto
            SET bestandsnaam = ?, locatie = ?, automodel = ?, beschrijving = ?,
                datum_gemaakt = ?, watermerk_versie = ?
            WHERE id = ?
            """,
            (foto.bestandsnaam, foto.locatie, foto.automodel, foto.beschrijving,
             foto.datum_gemaakt.isoformat(), int(foto.watermerk_versie), foto.id),
        )
        connectie.commit()
    finally:
        connectie.close()
        
def haal_op_post(post_id):
    # Geeft alle foto's terug die in de post met dit id zitten.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(FOTO_SELECT + """
            WHERE f.id IN (SELECT foto_id FROM foto_in_post WHERE post_id = ?)
            GROUP BY f.id
            ORDER BY f.bestandsnaam
        """, (post_id,))
        return [_rij_naar_foto(rij) for rij in cursor.fetchall()]
    finally:
        connectie.close()
        
def haal_niet_gepubliceerde_op():
    # Geeft alle foto's terug die in geen enkele post zitten, nieuwste eerst.
    connectie = maak_connectie()
    try:
        cursor = connectie.cursor()
        cursor.execute(FOTO_SELECT + """
            GROUP BY f.id
            HAVING COUNT(fp.post_id) = 0
            ORDER BY f.datum_gemaakt DESC, f.bestandsnaam
        """)
        return [_rij_naar_foto(rij) for rij in cursor.fetchall()]
    finally:
        connectie.close()