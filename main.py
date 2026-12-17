"""Startpunt van de applicatie."""

from data_layer.database import maak_tabellen 
from ui_layer.cli import start

def main():
    maak_tabellen()
    start()


if __name__ == "__main__":
    main()