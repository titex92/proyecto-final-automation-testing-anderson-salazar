"""Lectura de datos de prueba desde archivos externos (JSON y CSV)."""
import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_json(filename: str):
    """Lee un archivo JSON de la carpeta data/."""
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return json.load(f)


def read_csv(filename: str):
    """Lee un archivo CSV de la carpeta data/ y devuelve una lista de diccionarios."""
    with open(DATA_DIR / filename, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
