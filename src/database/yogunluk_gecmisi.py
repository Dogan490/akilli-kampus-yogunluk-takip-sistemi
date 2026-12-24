
from database.veritabani import baglanti_olustur


def yogunluk_gecmisini_getir():
    """Veritabanindaki gecmis yogunluk kayitlarini listeler."""

    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:
            imlec.execute("""
                SELECT
                    y.id,
                    a.alan_adi,
                    y.kisi_sayisi,
                    y.doluluk_orani,
                    y.yogunluk_seviyesi,
                    y.kayit_tarihi,
                    y.alan_id
                FROM yogunluk_kayitlari AS y
                INNER JOIN kampus_alanlari AS a
                    ON y.alan_id = a.id
                ORDER BY y.kayit_tarihi DESC;
            """)

            kayitlar = imlec.fetchall()

        return kayitlar

    finally:
        baglanti.close()


if __name__ == "__main__":
    kayitlar = yogunluk_gecmisini_getir()

    print("\n--- GECMIS YOGUNLUK KAYITLARI ---")

    if not kayitlar:
        print("Henuz yogunluk kaydi bulunmuyor.")

    for kayit in kayitlar:
        print(
            f"Kayit ID: {kayit[0]} | "
            f"Alan: {kayit[1]} | "
            f"Kisi: {kayit[2]} | "
            f"Doluluk: %{kayit[3]} | "
            f"Seviye: {kayit[4]} | "
            f"Tarih: {kayit[5]}"
        )
