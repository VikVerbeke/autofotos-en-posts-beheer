"""Dit bestand leest de instellingen van de applicatie uit het .env-bestand."""

from pathlib import Path

from environs import Env

# De map waarin dit bestand staat = de hoofdmap van het project
PROJECT_MAP = Path(__file__).resolve().parent

env = Env()
env.read_env()  # zoekt het .env-bestand vanaf deze map

# Pad naar de database
DATABASE_PAD = PROJECT_MAP / env.str("DATABASE_PAD")

# Map waarin de CSV-rapporten worden opgeslagen
RAPPORT_MAP = PROJECT_MAP / env.str("RAPPORT_MAP")