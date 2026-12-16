"""Domeinlaag: de klassen Foto en Post."""

# Door deze imports hier te zetten zullen de klassen direct aan deze package hangen als iets de package domain importeerd. 
from .foto import Foto
from .post import Post

# Deze lijn lijst op wat deze package aanbiedt. 
__all__ = ["Foto", "Post"]