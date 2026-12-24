# Akıllı Kampüs Yoğunluk Takip Sistemi

## 1. Projenin Amacı

Bu projenin amacı, kampüs içerisindeki yemekhane, kütüphane ve ortak kullanım alanları gibi bölgelerde video görüntülerinden insan tespiti ve sayımı yaparak alanların yoğunluk durumunu analiz etmektir.

Sistem; görüntü işleme ve derin öğrenme tekniklerini kullanarak bölgesel yoğunluk takibi, kapasite kontrolü ve geçmiş verilerin raporlanmasını sağlayan web tabanlı bir prototip olarak geliştirilmektedir.

## 2. Kullanılan Teknolojiler

- Python 3.11
- YOLOv8n: İnsan tespiti
- ByteTrack: Nesne takibi
- OpenCV: Video işleme
- NumPy: Sayısal işlemler
- Matplotlib: Grafik ve görselleştirme
- FastAPI: Backend ve REST API
- PostgreSQL: Veritabanı
- Psycopg: PostgreSQL bağlantısı
- HTML, CSS ve JavaScript: Web arayüzü
- Chart.js: Yoğunluk grafikleri
- Git ve GitHub: Sürüm kontrolü

## 3. Mevcut Özellikler

1. Video dosyalarının analiz edilmesi
2. YOLOv8n ile insan tespiti
3. ByteTrack ile insan takibi
4. Toplam kişi sayısının hesaplanması
5. Kampüs alanlarının veritabanında saklanması
6. Video üzerinde özel ilgi bölgelerinin (ROI) belirlenmesi
7. Belirlenen bölgeye göre kişi sayımı
8. Yoğunluk analizi ve ısı haritası oluşturulması
9. Alan kapasitesinin kontrol edilmesi ve yoğunluk uyarıları
10. Analiz sonuçlarının PostgreSQL veritabanında saklanması
11. Güncel yoğunluk bilgilerinin görüntülenmesi
12. Yoğunluk geçmişinin listelenmesi
13. Seçilen kampüs alanına göre yoğunluk grafiğinin güncellenmesi
14. CSV formatında yoğunluk raporu indirilmesi
15. FastAPI tabanlı web yönetim paneli

## 4. Projenin Çalışma Yaklaşımı

İlk sürümde önceden eğitilmiş YOLOv8n modeli kullanılmaktadır. CrowdHuman veri setiyle yeniden eğitim yapılması ilk sürümün kapsamına dahil değildir.

Sistem mevcut sürümde önceden kaydedilmiş video dosyaları üzerinden çalışmaktadır. Analiz sırasında kampüs alanı veritabanından seçilir ve belirlenen alanın kapasite bilgisi kullanılır.

Video analizinden elde edilen yoğunluk kayıtları PostgreSQL veritabanına kaydedilir. Web paneli üzerinden güncel yoğunluk, geçmiş kayıtlar, grafikler ve CSV raporları görüntülenebilir.

## 5. Gizlilik ve Kullanım Sınırları

- Yüz tanıma yapılmamaktadır.
- Kişisel kimlik tespiti yapılmamaktadır.
- Sistem insan tespiti, takibi ve yoğunluk analizi amacıyla kullanılmaktadır.
- Geliştirme ve test aşamalarında uygun açık erişimli veya izinli video kayıtları kullanılmaktadır.

## 6. Gelecek Sürüm (v2.0)

- Canlı kamera desteği
- Birden fazla kameradan veri alma
- Geçmiş yoğunluk verilerinden yoğunluk tahmini
- Gelişmiş raporlama ve analiz özellikleri
- Daha kapsamlı web paneli
