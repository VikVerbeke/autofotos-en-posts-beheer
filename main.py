"""Startpunt van de applicatie."""

from data_layer.database import maak_tabellen 

def main():
    maak_tabellen()
    print("Autofoto's en posts beheer")
    print("De database is nu klaar.") 


if __name__ == "__main__":
    main()