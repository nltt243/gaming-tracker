# Gaming Tracker

## 1. Beschrijving

Gaming Tracker is een command line applicatie ontwikkeld in Python waarmee gebruikers hun videogames en speelsessies kunnen beheren.

De applicatie maakt het mogelijk om games te registreren, speelactiviteiten bij te houden, statistieken te berekenen en rapporten te genereren.

Alle gegevens worden permanent opgeslagen in een SQLite-database.

## 2. Doel van de applicatie

Het doel van Gaming Tracker is om gebruikers een overzicht te geven van hun gamingactiviteiten. Gebruikers kunnen bijhouden welke games ze spelen, hoeveel tijd ze eraan besteden en welke games ze het meest spelen.

## 3. Functionaliteiten

### Gamebeheer

- Games toevoegen.
- Alle games bekijken.
- Games zoeken op naam, genre of platform.
- Games aanpassen.
- Games verwijderen.

### Speelsessiebeheer

- Speelsessies registreren.
- Alle speelsessies bekijken.
- Speelsessies per game bekijken.
- Speelsessies aanpassen.
- Speelsessies verwijderen.

### Statistieken

- Totale speeltijd in minuten en uren.
- Totaal aantal games.
- Totaal aantal speelsessies.
- Gemiddelde duur van een speelsessie.
- Speeltijd per game.
- Meest gespeelde game.
- Ranking van games op basis van speeltijd.

### Rapportering

- CSV-rapport genereren.
- Speeltijd per game exporteren.
- Rapporten openen in bijvoorbeeld Microsoft Excel.

### Validatie en exception handling

- Controle van verplichte velden.
- Controle van numerieke invoer.
- Controle van beoordelingen.
- Controle van datums en speelduur.
- Controle van bestaande games en speelsessies.
- Bescherming tegen het verwijderen van games met gekoppelde speelsessies.

## 4. Gebruikte technologieën

- Python 3.15.3
- SQLite
- Spyder 6
- Git
- GitHub

## 5. Architectuur

De applicatie is opgebouwd volgens het principe van Layered Architecture.

- **Domain Layer:** bevat de domeinklassen Game en Speelsessie en de eigen exception class.
- **Data Layer:** beheert de databaseverbinding en SQL-query's.
- **Service Layer:** bevat de businesslogica, validatie, statistieken en rapportering.
- **UI Layer:** bevat het interactieve terminalmenu.

## 6. Projectstructuur

```text
gaming-tracker/
├── domain/
│   ├── __init__.py
│   ├── game.py
│   ├── speelsessie.py
│   └── exceptions.py
├── data_layer/
│   ├── __init__.py
│   ├── database.py
│   ├── game_repository.py
│   └── speelsessie_repository.py
├── service_layer/
│   ├── __init__.py
│   ├── game_service.py
│   ├── speelsessie_service.py
│   ├── statistieken.py
│   └── rapport.py
├── ui_layer/
│   ├── __init__.py
│   └── cli.py
├── main.py
├── seed.py
├── settings.example.py
├── requirements.txt
├── .gitignore
└── README.md
```

De mappen `data` en `reports` worden automatisch aangemaakt wanneer ze nodig zijn.

## 7. Installatie

### Stap 1: Repository klonen

```powershell
git clone https://github.com/nltt243/gaming-tracker.git
cd gaming-tracker
```

### Stap 2: Virtual environment aanmaken

```powershell
python -m venv .venv
```

### Stap 3: Virtual environment activeren

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Indien PowerShell het activatiescript blokkeert:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Voer daarna het activatiecommando opnieuw uit.

### Stap 4: Dependencies installeren

```powershell
python -m pip install -r requirements.txt
```

### Stap 5: Configuratiebestand aanmaken

Kopieer het voorbeeldbestand naar `settings.py`.

```powershell
Copy-Item settings.example.py settings.py
```

In dit bestand kunnen de locaties van de database en de CSV-rapporten aangepast worden.

## 8. Database

De applicatie maakt automatisch een SQLite-database aan wanneer ze voor het eerst wordt uitgevoerd.

Standaardlocatie:

```text
data/gaming.db
```

De database bevat twee tabellen:

- `game`
- `speelsessie`

Er bestaat een one-to-many-relatie tussen beide tabellen. Een game kan meerdere speelsessies hebben, maar iedere speelsessie behoort tot precies één game.

Een voorbeelddatabase met gegevens wordt afzonderlijk ingediend.

Om zelf voorbeeldgegevens te genereren in een lege database:

```powershell
python seed.py
```

## 9. Applicatie uitvoeren

Start de applicatie vanuit de hoofdmap van het project:

```powershell
python main.py
```

Het hoofdmenu verschijnt vervolgens in de terminal.

```text
========== GAMING TRACKER ==========
1. Games beheren
2. Speelsessies beheren
3. Statistieken bekijken
4. CSV-rapport genereren
0. Afsluiten
====================================
```

## 10. Rapportering

CSV-rapporten worden standaard opgeslagen in de map:

```text
reports/
```

De bestandsnaam bevat de datum waarop het rapport gegenereerd werd.

Bijvoorbeeld:

```text
gaming_report_2026-12-31.csv
```

De rapporten gebruiken een puntkomma als scheidingsteken en kunnen geopend worden in Microsoft Excel.

## 11. Versiebeheer

Tijdens de ontwikkeling werd Git gebruikt om wijzigingen en verschillende ontwikkelingsfasen bij te houden.

De virtual environment, lokale instellingen, databasebestanden en gegenereerde rapporten worden uitgesloten van versiebeheer via `.gitignore`.

## 12. Auteur

Grace Noah Lutete

r1058394

VIVES – Toegepaste Informatica
