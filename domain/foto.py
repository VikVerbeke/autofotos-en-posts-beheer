"""Domeinklasse Foto."""

from dataclasses import dataclass
from datetime import date

@dataclass # Dataklasse aangezien ze vooral data draagt. 
class Foto:
    INSTA_ACHTERVOEGSEL = " - RAND.jpg"
    WM_ACHTERVOEGSEL = " - RAND - WM.jpg" # WM staat voor watermerk

    bestandsnaam: str
    locatie: str
    automodel: str
    datum_gemaakt: date
    beschrijving: str = ""
    watermerk_versie: bool = False
    aantal_posts: int = 0
    id: int | None = None

    def insta_bestandsnaam(self): # Geeft de bestandsnaam + het instagram achtervoegsel (- RAND.jpg)
        return self.bestandsnaam + Foto.INSTA_ACHTERVOEGSEL

    def wm_bestandsnaam(self): # Geeft de bestandsnaam + het watermerk achtervoegsel (- RAND - WM.jpg)
        if not self.watermerk_versie:  # Controle of ik reeds een watermerk versie van een foto heb gemaakt. 
            return None
        return self.bestandsnaam + Foto.WM_ACHTERVOEGSEL

    def is_gepubliceerd(self):
        # Een foto is gepubliceerd als ze in minstens één post zit.
        return self.aantal_posts > 0

    def __str__(self):
        return (f"[{self.id}]: {self.bestandsnaam} | {self.automodel} | "
                f"{self.locatie} | {self.datum_gemaakt.isoformat()}")
