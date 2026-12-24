
import cv2
import numpy


class YogunlukHaritasi:

    def __init__(self):
        self.heatmap = None

    def harita_guncelle(self, kare, kutular, bolge_noktalari):

        yukseklik, genislik = kare.shape[:2]

        # Ilk karede bos yogunluk haritasi olustur
        if self.heatmap is None:
            self.heatmap = numpy.zeros(
                (yukseklik, genislik),
                dtype=numpy.float32
            )

        # Secilen bolgenin sinirlarini hazirla
        bolge_maskesi = numpy.array(
            bolge_noktalari,
            dtype=numpy.int32
        ).reshape((-1, 1, 2))

        # Tespit edilen kisilerin merkez noktalarini al
        if kutular is not None and len(kutular) > 0:

            koordinatlar = kutular.xyxy.cpu().numpy()

            for koordinat in koordinatlar:

                x1, y1, x2, y2 = koordinat

                merkez_x = int((x1 + x2) / 2)
                merkez_y = int((y1 + y2) / 2)

                # Kisinin secilen bolgede olup olmadigini kontrol et
                sonuc = cv2.pointPolygonTest(
                    bolge_maskesi,
                    (merkez_x, merkez_y),
                    False
                )

                if sonuc >= 0:

                    # Kisi konumunu yogunluk haritasina ekle
                    cv2.circle(
                        self.heatmap,
                        (merkez_x, merkez_y),
                        20,
                        1,
                        -1
                    )

        # Haritada henuz veri yoksa orijinal kareyi dondur
        if numpy.max(self.heatmap) == 0:
            return kare

        # Yogunluk noktalarini yumusat
        yumusak_harita = cv2.GaussianBlur(
            self.heatmap,
            (0, 0),
            15
        )

        # Degerleri 0-255 araligina getir
        normalize_harita = cv2.normalize(
            yumusak_harita,
            None,
            0,
            255,
            cv2.NORM_MINMAX
        ).astype(numpy.uint8)

        # Renkli heatmap olustur
        renkli_harita = cv2.applyColorMap(
            normalize_harita,
            cv2.COLORMAP_JET
        )

        # Secilen bolgeyi maskele
        maske = numpy.zeros(
            (yukseklik, genislik),
            dtype=numpy.uint8
        )

        cv2.fillPoly(
            maske,
            [numpy.array(bolge_noktalari, dtype=numpy.int32)],
            255
        )

        # Heatmap ile video goruntusunu birlestir
        birlesik = cv2.addWeighted(
            kare,
            0.6,
            renkli_harita,
            0.4,
            0
        )

        sonuc_kare = kare.copy()
        sonuc_kare[maske > 0] = birlesik[maske > 0]

        return sonuc_kare
