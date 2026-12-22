# autofotos-en-posts-beheer
Een command line-applicatie om mijn autofoto's en Instagram-posts te beheren.

# Doel
Als (amateur) autofotgraaf heb ik veel foto's in mijn bezit, vaak in twee versies. Een versie met en een zonder watermerk.
De foto's zonder watermerk zijn om te posten op sociale media, de foto's met watermerk zijn foto's die te downloaden zijn op mijn website.

Deze tool geeft een centrale plaats om volgende zaken te doen: 

- een overzicht te hebben van al mijn foto's (op basis van bestandsnaam, om zo snel foto's terug te vinden op mijn laptop)
- bij te houden welke foto's in welke Instagram-posts zitten
- te zien welke foto's nog niet gepubliceerd zijn
- het aantal likes per post op te volgen

# Installatie

```bash
git clone https://github.com/VikVerbeke/autofotos-en-posts-beheer.git
cd autofotos-en-posts-beheer
python -m venv .venv
```

# Instellingenbestand

De instellingen staan in een `.env`-bestand in de hoofdmap van dit project.
Dit bestand zit logischerwijs niet in mijn repository. U kunt wel een voorbeeld terugvinden in: `.env.example`.

1. Kopieer het voorbeeld: `copy .env.example .env`
2. Pas de waarden in `.env` aan.

| Instelling | Betekenis | Voorbeeld |
|------------|-----------|-----------|
| `DATABASE_PAD` | Locatie van de SQLite-database. Een relatief pad wordt berekend vanaf de projectmap. | `autofotos.db` |
| `RAPPORT_MAP` | Map waarin de CSV-rapporten worden opgeslagen. Wordt automatisch aangemaakt. | `rapporten` |

# Gebruik