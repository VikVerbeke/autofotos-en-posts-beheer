"""Dit bestand zal de verbinding met de SQLite-database en het aanmaken van de tabellen verzorgen."""

import sqlite3

from config import DATABASE_PAD


def maak_connectie(): # We moeten natuurlijk eerst een connectie hebben met de database. 
    """Geeft een nieuwe connectie met de database terug."""
    connectie = sqlite3.connect(DATABASE_PAD)
    # Daar SQLite standaard foreign keys niet controleert zullen de wit inschakelen/wel doen.
    connectie.execute("PRAGMA foreign_keys = ON")
    return connectie


def maak_tabellen():
    # Maakt de tabellen aan indien ze nog niet bestaan.
    connectie = maak_connectie()
    try:
        connectie.executescript( # We gebruiken executescript en niet execute omdat we zo meerdere SQL-statements kunnen uitvoeren.
            """
            CREATE TABLE IF NOT EXISTS foto (
                id               INTEGER PRIMARY KEY AUTOINCREMENT,
                bestandsnaam     TEXT    NOT NULL UNIQUE,
                locatie          TEXT    NOT NULL,
                automodel        TEXT    NOT NULL,
                beschrijving     TEXT,
                datum_gemaakt    TEXT    NOT NULL,
                watermerk_versie INTEGER NOT NULL DEFAULT 0
                                 CHECK (watermerk_versie IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS post (
                id                 INTEGER PRIMARY KEY AUTOINCREMENT,
                datum_gepubliceerd TEXT    NOT NULL,
                likes              INTEGER NOT NULL DEFAULT 0
                                   CHECK (likes >= 0)
            );

            CREATE TABLE IF NOT EXISTS foto_in_post (
                post_id INTEGER NOT NULL,
                foto_id INTEGER NOT NULL,
                PRIMARY KEY (post_id, foto_id),
                FOREIGN KEY (post_id) REFERENCES post (id) ON DELETE CASCADE,
                FOREIGN KEY (foto_id) REFERENCES foto (id) ON DELETE CASCADE
            );
            """
        )
    finally:
        connectie.close()