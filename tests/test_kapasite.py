
import sys
from pathlib import Path

# Projenin src klasorunu Python yoluna ekle
PROJE_DIZINI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from capacity.kapasite_yonetimi import KapasiteYonetimi


def main():

    # Kutuphane kapasitesini belirle
    kapasite = KapasiteYonetimi(
        alan_adi="Kutuphane",
        maksimum_kapasite=80
    )

    # Ornek anlik kisi sayisi
    kisi_sayisi = 65

    # Doluluk oranini hesapla
    doluluk = kapasite.doluluk_orani_hesapla(kisi_sayisi)

    # Uyari durumunu belirle
    uyari = kapasite.uyari_durumu_belirle(doluluk)

    # Sonuclari ekrana yazdir
    print("Alan:", kapasite.alan_adi)
    print("Maksimum kapasite:", kapasite.maksimum_kapasite)
    print("Anlik kisi sayisi:", kisi_sayisi)
    print("Doluluk orani:", doluluk, "%")
    print("Uyari durumu:", uyari)


if __name__ == "__main__":
    main()
