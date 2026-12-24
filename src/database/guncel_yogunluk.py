
from database.veritabani import baglanti_olustur


def guncel_yogunlugu_getir(alan_id):
    """Belirtilen alanin en son yogunluk kaydini getirir."""

    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:
            imlec.execute("""
                SELECT
                    id,
                    alan_id,
                    kisi_sayisi,
                    doluluk_orani,
                    yogunluk_seviyesi,
                    kayit_tarihi
                FROM yogunluk_kayitlari
                WHERE alan_id = %s
                ORDER BY kayit_tarihi DESC
                LIMIT 1;
            """, (alan_id,))

            kayit = imlec.fetchone()

        return kayit

    finally:
        baglanti.close()
