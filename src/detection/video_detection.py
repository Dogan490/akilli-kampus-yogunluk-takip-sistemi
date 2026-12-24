
from pathlib import Path

import cv2
import numpy

from ultralytics import YOLO

from roi.bolge_tanimlama import BolgeTanimlama
from counting.kisi_sayimi import KisiSayimi
from density.yogunluk_analizi import YogunlukAnalizi
from capacity.kapasite_yonetimi import KapasiteYonetimi
from density.yogunluk_haritasi import YogunlukHaritasi
from database.yogunluk_kaydet import yogunluk_kaydet


PROJE_DIZINI = Path(__file__).resolve().parents[2]
MODEL_YOLU = PROJE_DIZINI / "models" / "yolov8n.pt"


class VideoInsanTespit:

    def __init__(self, alan_id, alan_adi, maksimum_kapasite):

        self.model = YOLO(str(MODEL_YOLU))

        # Veritabanindan gelen kampus alani bilgileri
        self.alan_id = alan_id
        self.alan_adi = alan_adi
        self.maksimum_kapasite = maksimum_kapasite

        # Veritabanina kayit araligi (saniye)
        self.kayit_araligi = 5

    def video_analiz_et(self, video_yolu):

        # Son kayit yapilan kareyi takip et
        son_kayit_zamani = 0

        # Video dosyasini ac
        video = cv2.VideoCapture(str(video_yolu))

        if not video.isOpened():
            print("Video dosyasi acilamadi!")
            return

        # Videonun FPS bilgisini al
        video_fps = video.get(cv2.CAP_PROP_FPS)

        if video_fps <= 0:
            video_fps = 30

        # Bes saniyelik kayit icin kare sayisi
        kayit_kare_araligi = max(
            1,
            int(video_fps * self.kayit_araligi)
        )

        print("Video analizi baslatildi!")
        print("Video FPS:", video_fps)
        print("Kayit araligi:", self.kayit_araligi, "saniye")

        # Ilk kareyi bolge secimi icin oku
        basarili, ilk_kare = video.read()

        if not basarili:
            print("Videodan kare okunamadi!")
            video.release()
            return

        # ROI bolgesini sec
        bolge_tanimlayici = BolgeTanimlama()
        bolge_noktalari = bolge_tanimlayici.bolge_sec(ilk_kare)

        if len(bolge_noktalari) < 3:
            print("Gecerli bir bolge secilmedi!")
            video.release()
            return

        # Videoyu bastan baslat
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)

        # Analiz modullerini olustur
        sayim = KisiSayimi()
        yogunluk_analizi = YogunlukAnalizi()
        heatmap = YogunlukHaritasi()

        kapasite = KapasiteYonetimi(
            alan_adi=self.alan_adi,
            maksimum_kapasite=self.maksimum_kapasite
        )

        # Video penceresini olustur
        pencere_adi = "Akilli Kampus - Kisi Takibi"

        cv2.namedWindow(
            pencere_adi,
            cv2.WINDOW_NORMAL
        )

        try:

            while True:

                basarili, kare = video.read()

                if not basarili:
                    break

                # YOLO ve ByteTrack ile insan tespiti
                sonuc = self.model.track(
                    source=kare,
                    persist=True,
                    tracker="bytetrack.yaml",
                    classes=[0],
                    conf=0.50,
                    imgsz=640,
                    verbose=False
                )

                # Tespit kutularini goruntuye ciz
                isaretli_kare = sonuc[0].plot()

                # ROI bolgesini ciz
                bolge_maskesi = numpy.array(
                    bolge_noktalari,
                    dtype=numpy.int32
                )

                cv2.polylines(
                    isaretli_kare,
                    [bolge_maskesi],
                    True,
                    (0, 255, 255),
                    3
                )

                # Tespit edilen kutulari al
                kutular = sonuc[0].boxes

                # Anlik ve toplam kisi sayisini hesapla
                bolgedeki_kisi_sayisi, toplam_kisi = (
                    sayim.sayim_guncelle(
                        kutular,
                        bolge_noktalari
                    )
                )

                # Yogunluk seviyesini hesapla
                yogunluk = yogunluk_analizi.yogunluk_hesapla(
                    bolgedeki_kisi_sayisi
                )

                # Yogunluk seviyesine gore renk belirle
                yogunluk_rengi = yogunluk_analizi.yogunluk_rengi(
                    yogunluk
                )

                # Doluluk oranini hesapla
                doluluk_orani = kapasite.doluluk_orani_hesapla(
                    bolgedeki_kisi_sayisi
                )

                # Kapasite uyari durumunu belirle
                uyari_durumu = kapasite.uyari_durumu_belirle(
                    doluluk_orani
                )

                # Veritabanina bes saniyede bir kayit yap
                mevcut_kare = int(
                    video.get(cv2.CAP_PROP_POS_FRAMES)
                )

                if (
                    mevcut_kare - son_kayit_zamani
                    >= kayit_kare_araligi
                ):

                    try:
                        kayit_id = yogunluk_kaydet(
                            alan_id=self.alan_id,
                            kisi_sayisi=bolgedeki_kisi_sayisi,
                            doluluk_orani=doluluk_orani,
                            yogunluk_seviyesi=yogunluk
                        )

                        son_kayit_zamani = mevcut_kare

                        print(
                            f"Video kaydi eklendi! "
                            f"Kayit ID: {kayit_id}"
                        )

                    except Exception as hata:
                        print(
                            f"Veritabani kayit hatasi: {hata}"
                        )

                        # Ayni karede tekrar tekrar denememesi icin
                        son_kayit_zamani = mevcut_kare

                # Heatmap haritasini guncelle
                heatmapli_kare = heatmap.harita_guncelle(
                    isaretli_kare,
                    kutular,
                    bolge_noktalari
                )

                # Anlik kisi sayisini goster
                cv2.putText(
                    heatmapli_kare,
                    f"Bolgedeki Kisi: {bolgedeki_kisi_sayisi}",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    (0, 255, 0),
                    2
                )

                # Toplam kisi sayisini goster
                cv2.putText(
                    heatmapli_kare,
                    f"Toplam Kisi: {toplam_kisi}",
                    (30, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    (0, 255, 255),
                    2
                )

                # Yogunluk seviyesini goster
                cv2.putText(
                    heatmapli_kare,
                    f"Yogunluk: {yogunluk}",
                    (30, 130),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    yogunluk_rengi,
                    2
                )

                # Doluluk oranini goster
                cv2.putText(
                    heatmapli_kare,
                    f"Doluluk: %{doluluk_orani}",
                    (30, 170),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    (255, 255, 255),
                    2
                )

                # Kapasite uyarisini goster
                uyari_rengi = (
                    (0, 0, 255)
                    if doluluk_orani >= 80
                    else (0, 255, 0)
                )

                cv2.putText(
                    heatmapli_kare,
                    f"Durum: {uyari_durumu}",
                    (30, 210),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    uyari_rengi,
                    2
                )

                # Goruntuyu ekrana sigdir
                ekran_genislik = 800
                ekran_yukseklik = 500

                yukseklik, genislik = heatmapli_kare.shape[:2]

                oran = min(
                    ekran_genislik / genislik,
                    ekran_yukseklik / yukseklik,
                    1.0
                )

                yeni_genislik = int(genislik * oran)
                yeni_yukseklik = int(yukseklik * oran)

                kucuk_goruntu = cv2.resize(
                    heatmapli_kare,
                    (yeni_genislik, yeni_yukseklik)
                )

                # Pencere boyutunu ayarla
                cv2.resizeWindow(
                    pencere_adi,
                    yeni_genislik,
                    yeni_yukseklik
                )

                # Son goruntuyu ekranda goster
                cv2.imshow(
                    pencere_adi,
                    kucuk_goruntu
                )

                # Q tusu ile videodan cik
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

        finally:
            video.release()
            cv2.destroyAllWindows()

            print("Video analizi tamamlandi!")
