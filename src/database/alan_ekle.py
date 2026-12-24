
from database.veritabani import baglanti_olustur


def alan_ekle(alan_adi, maksimum_kapasite, konum):
    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:
            imlec.execute(
                """
                INSERT INTO kampus_alanlari
                (alan_adi, maksimum_kapasite, konum)
                VALUES (%s, %s, %s)
                RETURNING id;
                """,
                (alan_adi, maksimum_kapasite, konum)
            )

            alan_id = imlec.fetchone()[0]

        baglanti.commit()
        print("Kampus alani basariyla eklendi!")
        print("Alan ID:", alan_id)

    except Exception:
        baglanti.rollback()
        raise

    finally:
        baglanti.close()


