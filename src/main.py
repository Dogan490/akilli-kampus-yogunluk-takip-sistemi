
from pathlib import Path
import sys

PROJE_DIZINI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from detection.video_detection import VideoInsanTespit
from database.alanlari_getir import alanlari_getir


# Test videosunun konumu
VIDEO_YOLU = PROJE_DIZINI / "data" / "raw" / "test_video2.mp4"


def main():

    # Veritabanindaki kampus alanlarini getir
    alanlar = alanlari_getir()

    if not alanlar:
        print("Veritabaninda kayitli kampus alani bulunamadi!")
        return

    print("\n--- KAMPUS ALANLARI ---")

    for alan in alanlar:
        alan_id, alan_adi, maksimum_kapasite = alan[:3]

        print(
            f"{alan_id} - {alan_adi} "
            f"(Maksimum kapasite: {maksimum_kapasite})"
        )

    # Kullaniciya alan secimi yaptir
    try:
        secilen_id = int(input("\nAnaliz yapilacak alanin ID numarasini girin: "))
    except ValueError:
        print("Lutfen gecerli bir sayi girin!")
        return

    # Secilen alani bul
    secilen_alan = next(
        (alan for alan in alanlar if alan[0] == secilen_id),
        None
    )

    if secilen_alan is None:
        print("Gecersiz alan ID numarasi!")
        return

    if not VIDEO_YOLU.exists():
        print("Test videosu bulunamadi!")
        print(f"Beklenen konum: {VIDEO_YOLU}")
        return

    alan_id, alan_adi, maksimum_kapasite = secilen_alan[:3]

    print("\nSecilen alan:", alan_adi)
    print("Maksimum kapasite:", maksimum_kapasite)

    # Secilen alan bilgileriyle video analizini baslat
    analiz = VideoInsanTespit(
        alan_id=alan_id,
        alan_adi=alan_adi,
        maksimum_kapasite=maksimum_kapasite
    )

    analiz.video_analiz_et(VIDEO_YOLU)


if __name__ == "__main__":
    main()
