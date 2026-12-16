"""Domeinklasse Post."""

from datetime import date

from domain.foto import Foto


class Post:
    """Een Instagram-post met één of meerdere foto's."""

    def __init__(self, datum_gepubliceerd, likes=0, fotos=None, id=None):
        self.__datum_gepubliceerd = datum_gepubliceerd
        self.__likes = 0
        self.set_likes(likes)          # via een setter, zodat ook hier gecontroleerd wordt
        self.__fotos = fotos if fotos is not None else []
        self.__id = id


    def get_id(self):
        return self.__id

    def get_datum_gepubliceerd(self):
        return self.__datum_gepubliceerd

    def get_likes(self):
        return self.__likes

    def get_fotos(self):
        return list(self.__fotos)      # een kopie, zodat niemand de lijst ongemerkt wijzigt

    
    def set_id(self, id):
        self.__id = id

    def set_likes(self, likes):
        if not isinstance(likes, int) or likes < 0: # Controle of de input wel een getal is en of het geen negatief getal is.
            raise ValueError("Het aantal likes moet een geheel getal van 0 of meer zijn.")
        self.__likes = likes

    
    def voeg_foto_toe(self, foto):
        if foto not in self.__fotos: # Voegt een foto toe aan de post, tenzij ze er al in zit.
            self.__fotos.append(foto)

    def aantal_fotos(self):
        return len(self.__fotos)

    def __str__(self):
        return (f"[{self.__id}]: Post van {self.__datum_gepubliceerd.isoformat()} | "
                f"{self.__likes} likes | {self.aantal_fotos()} foto('s)")


if __name__ == "__main__":
    foto1 = Foto("CADY_1069-512 TR achterkant", "CADY", "Ferrari 512 TR",
                 date(2026, 11, 2))
    foto2 = Foto("CADY_1070-512 TR voorkant", "CADY", "Ferrari 512 TR",
                 date(2026, 11, 2))

    post = Post(date(2026, 11, 5), likes=230)
    post.voeg_foto_toe(foto1)
    post.voeg_foto_toe(foto2)
    post.voeg_foto_toe(foto1)          # zit er al in, dus wordt niet dubbel toegevoegd
    print(post)

    post.set_likes(250)
    print(post)

    try:
        post.set_likes(-5)
    except ValueError as fout:
        print(f"Fout: {fout}")