
import cv2
import numpy


class BolgeTanimlama:

    def __init__(self):
        self.noktalar = []
        self.pencere_adi = "Klavye ile Bolge Secimi"

    def bolge_sec(self, kare):

        self.noktalar = []

        orijinal_yukseklik, orijinal_genislik = kare.shape[:2]

        ekran_genislik = 1000
        ekran_yukseklik = 650

        oran = min(
            ekran_genislik / orijinal_genislik,
            ekran_yukseklik / orijinal_yukseklik,
            1.0
        )

        yeni_genislik = int(orijinal_genislik * oran)
        yeni_yukseklik = int(orijinal_yukseklik * oran)

        kucuk_kare = cv2.resize(
            kare,
            (yeni_genislik, yeni_yukseklik)
        )

        imlec_x = yeni_genislik // 2
        imlec_y = yeni_yukseklik // 2

        hareket_mesafesi = 10

        cv2.namedWindow(self.pencere_adi)

        print("\n--- KLAVYE ILE BOLGE SECIMI ---")
        print("W: Yukari | S: Asagi")
        print("A: Sol | D: Sag")
        print("ENTER: Nokta ekle")
        print("U: Son noktayi geri al")
        print("F: Bolgeyi tamamla")
        print("Q: Iptal et\n")

        while True:

            goruntu = kucuk_kare.copy()

            for i, nokta in enumerate(self.noktalar):

                cv2.circle(
                    goruntu,
                    nokta,
                    5,
                    (0, 255, 0),
                    -1
                )

                if i > 0:
                    cv2.line(
                        goruntu,
                        self.noktalar[i - 1],
                        nokta,
                        (0, 255, 0),
                        2
                    )

            if len(self.noktalar) >= 3:
                cv2.polylines(
                    goruntu,
                    [numpy.array(self.noktalar, dtype=numpy.int32)],
                    True,
                    (0, 255, 255),
                    2
                )

            cv2.circle(
                goruntu,
                (imlec_x, imlec_y),
                8,
                (0, 0, 255),
                2
            )

            cv2.putText(
                goruntu,
                "WASD: Hareket | ENTER: Nokta ekle | U: Geri al",
                (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                2
            )

            cv2.putText(
                goruntu,
                "F: Tamamla | Q: Iptal",
                (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                2
            )

            cv2.imshow(self.pencere_adi, goruntu)

            tus = cv2.waitKey(30) & 0xFF

            if tus == ord("w"):
                imlec_y -= hareket_mesafesi

            elif tus == ord("s"):
                imlec_y += hareket_mesafesi

            elif tus == ord("a"):
                imlec_x -= hareket_mesafesi

            elif tus == ord("d"):
                imlec_x += hareket_mesafesi

            elif tus == 13:
                self.noktalar.append((imlec_x, imlec_y))
                print("Nokta eklendi:", imlec_x, imlec_y)

            elif tus == ord("u"):
                if self.noktalar:
                    self.noktalar.pop()
                    print("Son nokta geri alindi.")

            elif tus == ord("f"):
                if len(self.noktalar) >= 3:
                    break
                print("En az 3 nokta gerekli!")

            elif tus == ord("q"):
                self.noktalar = []
                break

            imlec_x = max(0, min(imlec_x, yeni_genislik - 1))
            imlec_y = max(0, min(imlec_y, yeni_yukseklik - 1))

        cv2.destroyWindow(self.pencere_adi)

        if self.noktalar:
            self.noktalar = [
                (
                    int(x / oran),
                    int(y / oran)
                )
                for x, y in self.noktalar
            ]

        return self.noktalar
