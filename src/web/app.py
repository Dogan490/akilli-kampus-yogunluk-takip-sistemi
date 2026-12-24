
import csv
import io

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, Response

from database.yogunluk_gecmisi import yogunluk_gecmisini_getir
from database.alanlari_getir import alanlari_getir
from database.guncel_yogunluk import guncel_yogunlugu_getir


app = FastAPI(
    title="Akilli Kampus Yogunluk Takip Sistemi",
    description="Kampus alanlarinin yogunluk takibi API servisi",
    version="1.0.0"
)

PROJE_DIZINI = Path(__file__).resolve().parent


app.mount(
    "/static",
    StaticFiles(directory=PROJE_DIZINI / "static"),
    name="static"
)


@app.get("/")
def ana_sayfa():
    return {
        "mesaj": "Akilli Kampus Yogunluk Takip Sistemi API'si calisiyor!"
    }


@app.get("/saglik")
def saglik_kontrolu():
    return {
        "durum": "Saglikli",
        "mesaj": "API basariyla calisiyor."
    }


@app.get("/yogunluk-gecmisi")
def yogunluk_gecmisi():
    kayitlar = yogunluk_gecmisini_getir()

    return [
        {
            "kayit_id": kayit[0],
            "alan_adi": kayit[1],
            "alan_id": kayit[6],
            "kisi_sayisi": kayit[2],
            "doluluk_orani": float(kayit[3]),
            "yogunluk_seviyesi": kayit[4],
            "kayit_tarihi": kayit[5].isoformat()
        }
        for kayit in kayitlar
    ]


@app.get("/alanlar")
def kampus_alanlari():
    alanlar = alanlari_getir()

    return [
        {
            "alan_id": alan[0],
            "alan_adi": alan[1],
            "maksimum_kapasite": alan[2],
            "konum": alan[3],
            "olusturma_tarihi": alan[4].isoformat()
        }
        for alan in alanlar
    ]


@app.get("/guncel-yogunluk/{alan_id}")
def guncel_yogunluk(alan_id: int):

    kayit = guncel_yogunlugu_getir(alan_id)

    if kayit is None:
        return {
            "mesaj": "Bu alan icin henuz yogunluk kaydi bulunmuyor."
        }

    return {
        "kayit_id": kayit[0],
        "alan_id": kayit[1],
        "kisi_sayisi": kayit[2],
        "doluluk_orani": float(kayit[3]),
        "yogunluk_seviyesi": kayit[4],
        "kayit_tarihi": kayit[5].isoformat()
    }


# Secilen alanin yogunluk gecmisini CSV olarak indir
@app.get("/rapor/csv/{alan_id}")
def csv_raporu_indir(alan_id: int):

    # Alanin veritabaninda bulunup bulunmadigini kontrol et
    alanlar = alanlari_getir()

    secilen_alan = next(
        (alan for alan in alanlar if alan[0] == alan_id),
        None
    )

    if secilen_alan is None:
        raise HTTPException(
            status_code=404,
            detail="Kampus alani bulunamadi."
        )

    # Yogunluk gecmisini getir
    kayitlar = yogunluk_gecmisini_getir()

    # Yalnizca secilen alana ait kayitlari al
    filtrelenmis_kayitlar = [
        kayit for kayit in kayitlar
        if kayit[6] == alan_id
    ]

    # CSV dosyasini bellege hazirla
    dosya = io.StringIO()
    yazici = csv.writer(dosya)

    # CSV basliklari
    yazici.writerow([
        "Kayit ID",
        "Alan Adi",
        "Kisi Sayisi",
        "Doluluk Orani (%)",
        "Yogunluk Seviyesi",
        "Kayit Tarihi"
    ])

    # Kayitlari CSV dosyasina yaz
    for kayit in filtrelenmis_kayitlar:
        yazici.writerow([
            kayit[0],
            kayit[1],
            kayit[2],
            float(kayit[3]),
            kayit[4],
            kayit[5].strftime("%d.%m.%Y %H:%M:%S")
        ])

    # Excel'in Turkce karakterleri dogru okumasini sagla
    csv_icerigi = "\ufeff" + dosya.getvalue()

    dosya.close()

    dosya_adi = f"yogunluk_raporu_alan_{alan_id}.csv"

    return Response(
        content=csv_icerigi,
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": (
                f'attachment; filename="{dosya_adi}"'
            )
        }
    )


@app.get("/panel")
def panel():
    html_dosyasi = PROJE_DIZINI / "templates" / "index.html"

    return FileResponse(html_dosyasi)
