
import cv2
import numpy


class KisiSayimi:

    def __init__(self):
        # Video boyunca bolgede gorulen benzersiz kisiler
        self.gorulen_kisiler = set()

    def sayim_guncelle(self, kutular, bolge_noktalari):

        # Bolge koordinatlarini OpenCV kontur formatina donustur
        bolge_maskesi = numpy.array(
            bolge_noktalari,
            dtype=numpy.int32
        ).reshape((-1, 1, 2))

        # Bu karede bolgede bulunan kisiler
        bolgedeki_kisiler = set()

        if kutular is not None and kutular.id is not None:

            takip_idleri = kutular.id.int().cpu().tolist()
            koordinatlar = kutular.xyxy.cpu().numpy()

            for takip_id, koordinat in zip(takip_idleri, koordinatlar):

                x1, y1, x2, y2 = koordinat

                # Insan kutusunun merkezini hesapla
                merkez_x = int((x1 + x2) / 2)
                merkez_y = int((y1 + y2) / 2)

                # Merkez secilen bolgenin icinde mi?
                sonuc = cv2.pointPolygonTest(
                    bolge_maskesi,
                    (merkez_x, merkez_y),
                    False
                )

                if sonuc >= 0:
                    bolgedeki_kisiler.add(takip_id)

        # Daha once gorulen kisileri kaydet
        self.gorulen_kisiler.update(bolgedeki_kisiler)

        # Anlik ve toplam sayilari dondur
        anlik_sayi = len(bolgedeki_kisiler)
        toplam_sayi = len(self.gorulen_kisiler)

        return anlik_sayi, toplam_sayi
