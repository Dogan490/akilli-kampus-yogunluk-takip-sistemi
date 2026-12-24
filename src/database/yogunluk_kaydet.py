
from database.veritabani import baglanti_olustur


def yogunluk_kaydet(alan_id, kisi_sayisi, doluluk_orani, yogunluk_seviyesi):
    """Yogunluk analiz sonucunu veritabanina kaydeder."""

    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:
            imlec.execute(
                """
                INSERT INTO yogunluk_kayitlari
                (alan_id, kisi_sayisi, doluluk_orani, yogunluk_seviyesi)
                VALUES (%s, %s, %s, %s)
                RETURNING id;
                """,
                (
                    alan_id,
                    kisi_sayisi,
                    doluluk_orani,
                    yogunluk_seviyesi
                )
            )

            kayit_id = imlec.fetchone()[0]

        baglanti.commit()

        print(f"Yogunluk kaydi basariyla eklendi! Kayit ID: {kayit_id}")

        return kayit_id

    except Exception:
        baglanti.rollback()
        raise

    finally:
        baglanti.close()
