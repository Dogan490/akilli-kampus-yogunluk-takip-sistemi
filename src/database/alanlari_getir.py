from database.veritabani import baglanti_olustur


def alanlari_getir():
    """Veritabanindaki kampus alanlarini listeler."""

    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:
            imlec.execute("""
                SELECT
                    id,
                    alan_adi,
                    maksimum_kapasite,
                    konum,
                    olusturma_tarihi
                FROM kampus_alanlari
                ORDER BY id;
            """)

            alanlar = imlec.fetchall()

        return alanlar

    finally:
        baglanti.close()