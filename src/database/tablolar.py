
from database.veritabani import baglanti_olustur


def tablolar_olustur():
    baglanti = baglanti_olustur()

    try:
        with baglanti.cursor() as imlec:

            # Kampus alanlarini tutan tablo
            imlec.execute("""
                CREATE TABLE IF NOT EXISTS kampus_alanlari (
                    id SERIAL PRIMARY KEY,
                    alan_adi VARCHAR(100) NOT NULL,
                    maksimum_kapasite INTEGER NOT NULL,
                    konum VARCHAR(200),
                    olusturma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    CHECK (maksimum_kapasite > 0)
                );
            """)

            # Yogunluk analizlerini tutan tablo
            imlec.execute("""
                CREATE TABLE IF NOT EXISTS yogunluk_kayitlari (
                    id SERIAL PRIMARY KEY,
                    alan_id INTEGER NOT NULL,
                    kisi_sayisi INTEGER NOT NULL,
                    doluluk_orani DECIMAL(5,2),
                    yogunluk_seviyesi VARCHAR(20),
                    kayit_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                    FOREIGN KEY (alan_id)
                    REFERENCES kampus_alanlari(id),

                    CHECK (kisi_sayisi >= 0)
                );
            """)

        baglanti.commit()
        print("Veritabani tablolari basariyla olusturuldu!")

    except Exception:
        baglanti.rollback()
        raise

    finally:
        baglanti.close()


if __name__ == "__main__":
    tablolar_olustur()
