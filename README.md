# autofotos-en-posts-beheer
Een command line-applicatie om mijn autofoto's en Instagram-posts te beheren.

# Doel
Als (amateur) autofotgraaf heb ik veel foto's in mijn bezit, vaak in twee versies. Een versie met en zonder watermerk.
De foto's zonder watermerk zijn om te posten op sociale media, de foto's met watermerk zijn foto's die te downloaden zijn op mijn website.

Deze tool geeft een centrale plaats om volgende zaken te doen: 

- een overzicht te hebben van al mijn foto's (op basis van bestandsnaam, om zo snel foto's terug te vinden op mijn laptop)
- bij te houden welke foto's in welke Instagram-posts zitten
- te zien welke foto's nog niet gepubliceerd zijn
- het aantal likes per post op te volgen

# Functionaliteiten

**Foto's**
- Foto toevoegen
- Foto opzoeken op: bestandsnaam, locatie, automodel of beschrijving
- Foto wijzigen
- Niet gepubliceerde foto's tonen
- Alle foto's tonen

**Posts**
- Post toevoegen (met een of meerdere foto's in)
- Likes van een post bijwerken
- Foto's toevoegen aan of verwijderen uit een bestaande post
- Alle posts tonen

**Rapporten (CSV)**
- Niet-gepubliceerde foto's
- Alle foto's
- Posts

## Projectstructuur

```
autofotos-en-posts-beheer/
├── main.py               Startpunt van de applicatie
├── config.py             Leest de instellingen uit .env
├── voorbeelddata.py      Vult een lege database met voorbeeldgegevens
├── .env.example          Voorbeeld van het instellingenbestand
├── requirements.txt      Benodigde packages
├── domain/               Domeinklassen Foto en Post
├── data_layer/           Databasetoegang (SQL)
├── service_layer/        Controles, logica en rapporten
└── ui_layer/             Menu's en interactie via de terminal
```

## Databasestructuur

De applicatie gebruikt een SQLite-database met drie tabellen:

**foto**
| Kolom | Type | Uitleg |
|-------|------|--------|
| id | INTEGER | Primaire sleutel (automatisch) |
| bestandsnaam | TEXT | Basisnaam van de foto, uniek |
| locatie | TEXT | Locatie of event, bv. CADY |
| automodel | TEXT | bv. Ferrari 512 TR |
| beschrijving | TEXT | Optioneel |
| datum_gemaakt | TEXT | Datum in het formaat JJJJ-MM-DD |
| watermerk_versie | INTEGER | 1 als er een versie met watermerk bestaat, anders 0 |

**post**
| Kolom | Type | Uitleg |
|-------|------|--------|
| id | INTEGER | Primaire sleutel (automatisch) |
| datum_gepubliceerd | TEXT | Datum in het formaat JJJJ-MM-DD |
| likes | INTEGER | Aantal likes (0 of meer) |

**foto_in_post** (koppeltabel)
| Kolom | Type | Uitleg |
|-------|------|--------|
| post_id | INTEGER | Verwijst naar post |
| foto_id | INTEGER | Verwijst naar foto |

Een foto kan in meerdere posts zitten en een post kan meerdere foto's bevatten.
Een foto geldt als gepubliceerd zodra ze in minstens één post zit.

## Installatie

1. Kloon de repository:
   ```
   git clone https://github.com/VikVerbeke/autofotos-en-posts-beheer.git
   cd autofotos-en-posts-beheer
   ```
2. Maak een virtuele omgeving aan en activeer ze:
   ```
   python -m venv .venv
   ```
   - Windows (cmd): `.venv\Scripts\activate.bat`
   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - Linux/Mac: `source .venv/bin/activate`
3. Installeer de benodigde packages:
   ```
   pip install -r requirements.txt
   ```
   `requirements.txt` bevat ook `spyder-kernels` en de packages die daarbij horen.
   Die zijn enkel nodig om de virtuele omgeving in Spyder te gebruiken, niet om de applicatie uit te voeren.
4. Maak het instellingenbestand aan (zie hieronder).

# Instellingenbestand

De instellingen staan in een `.env`-bestand in de hoofdmap van dit project.
Dit bestand zit logischerwijs niet in mijn repository. U kunt wel een voorbeeld terugvinden in: `.env.example`.

1. Kopieer het voorbeeld: `copy .env.example .env`
2. Pas de waarden in `.env` aan.

| Instelling | Betekenis | Voorbeeld |
|------------|-----------|-----------|
| `DATABASE_PAD` | Locatie van de SQLite-database. Een relatief pad wordt berekend vanaf de projectmap. | `autofotos.db` |
| `RAPPORT_MAP` | Map waarin de CSV-rapporten worden opgeslagen. Wordt automatisch aangemaakt. | `rapporten` |

## Voorbeelddatabase

Er zijn twee manieren om met voorbeeldgegevens te werken:

- **Meegeleverde database:** plaats het bestand `autofotos.db` in de projectmap
  (of op de locatie die je in `DATABASE_PAD` invult).
- **Zelf aanmaken:** stel in `.env` een `DATABASE_PAD` in waar nog geen database staat en voer uit:
  ```
  python voorbeelddata.py
  ```
  Het script vult enkel een lege database, bestaande gegevens worden nooit aangepast.

## Gebruik

Start de applicatie vanuit de projectmap:
```
python main.py
```

Het hoofdmenu bevat drie submenu's: **Foto's**, **Posts** en **Rapporten**.
In een submenu ga je met `h` terug naar het hoofdmenu. In het hoofdmenu stop je met `0`.

Aandachtspunten bij het ingeven:
- **Bestandsnaam:** geef enkel de basisnaam in, zonder ` - RAND.jpg` of ` - RAND - WM.jpg`.
  Bijvoorbeeld `CADY_1069-512 TR achterkant`. De applicatie toont zelf de volledige bestandsnamen
  van de Instagram-versie en (indien aanwezig) de watermerkversie.
- **Datums:** in het formaat `dd/mm/jjjj`, bv. `18/11/2026`.
- **Foto's in een post:** geef de id's in, gescheiden door komma's, bv. `1, 3`.
  Gebruik "Foto zoeken" of "Alle foto's tonen" om de id's op te zoeken.
- **Wijzigen:** druk op Enter om de huidige waarde te behouden.