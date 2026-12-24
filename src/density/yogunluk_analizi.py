
class YogunlukAnalizi:

    def __init__(self):
        # Baslangic yogunluk esikleri
        self.dusuk_sinir = 5
        self.orta_sinir = 15

    def yogunluk_hesapla(self, kisi_sayisi):

        if kisi_sayisi <= self.dusuk_sinir:
            return "Dusuk"

        elif kisi_sayisi <= self.orta_sinir:
            return "Orta"

        else:
            return "Yuksek"

    def yogunluk_rengi(self, yogunluk):

        renkler = {
            "Dusuk": (0, 255, 0),
            "Orta": (0, 165, 255),
            "Yuksek": (0, 0, 255)
        }

        return renkler.get(yogunluk, (255, 255, 255))

