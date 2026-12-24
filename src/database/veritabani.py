
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


# Projenin ana klasörünü bul
PROJE_DIZINI = Path(__file__).resolve().parents[2]

# .env dosyasindaki ayarlari yukle
load_dotenv(PROJE_DIZINI / ".env")


def baglanti_olustur():
    """PostgreSQL veritabanina baglanti kurar."""

    baglanti = psycopg.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

    return baglanti
