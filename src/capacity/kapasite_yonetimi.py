
class KapasiteYonetimi:

    def __init__(self, alan_adi, maksimum_kapasite):

        self.alan_adi = alan_adi
        self.maksimum_kapasite = maksimum_kapasite

    def doluluk_orani_hesapla(self, kisi_sayisi):

        if self.maksimum_kapasite <= 0:
            raise ValueError("Maksimum kapasite sifirdan buyuk olmalidir.")

        doluluk_orani = (
            kisi_sayisi / self.maksimum_kapasite
        ) * 100

        return round(doluluk_orani, 2)

    def uyari_durumu_belirle(self, doluluk_orani):

        if doluluk_orani < 50:
            return "Normal"

        elif doluluk_orani < 80:
            return "Dikkat"

        elif doluluk_orani <= 100:
            return "Yuksek Doluluk"

        else:
            return "Kapasite Asildi"
