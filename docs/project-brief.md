# Proje Tanımı (Project Brief)

## Proje adı

Akıllı Kampüs Yoğunluk Takip Sistemi

## Ekip bilgisi

- Çalışma şekli: Bireysel proje
- Proje yürütücüsü: [Ad Soyad]
- Öğrenci numarası: [Öğrenci Numarası]
- GitHub kullanıcı adı: Dogan490
- Proje, bireysel olarak geliştirilecek ve ders sorumlusu tarafından kontrol edilecektir.

## Problem

Üniversitelerin kütüphane, yemekhane ve ortak kullanım alanlarında yoğunluğun takip edilmesi, öğrencilerin uygun alanları tercih edebilmesi açısından önemlidir.

Yoğunluk bilgileri çoğunlukla doğrudan gözlem veya manuel kontrollerle öğrenilebilmektedir. Bu yöntemler anlık ve geçmişe yönelik yoğunluk takibini zorlaştırmaktadır.

Bu projede, video görüntülerinden kişi tespiti ve sayımı yapılarak kampüs alanlarının yoğunluk durumunun analiz edilmesi amaçlanmaktadır.

## Hedef kullanıcı / paydaş

- Üniversite öğrencileri
- Üniversite yönetimi
- Kütüphane ve yemekhane gibi ortak kullanım alanlarından sorumlu birimler

Öncelikli hedef kullanıcı, kampüs alanlarının yoğunluk bilgilerini takip etmek isteyen yetkili kişilerdir.

## Temel kullanım senaryoları

- Yetkili kullanıcı, analiz edilecek kampüs alanını seçer.
- Sistem, önceden kaydedilmiş video üzerinden insan tespiti ve takibi gerçekleştirir.
- Belirlenen bölge içerisindeki kişi sayısı hesaplanır.
- Alan kapasitesine göre yoğunluk durumu ve uyarılar oluşturulur.
- Analiz sonuçları veritabanına kaydedilir.
- Kullanıcı web panelinden güncel yoğunluğu ve geçmiş kayıtları görüntüler.
- Kullanıcı yoğunluk geçmişini grafik üzerinden inceleyebilir ve CSV raporu indirebilir.

## Projenin amacı / değer önerisi

Projenin amacı, kampüs içerisindeki ortak kullanım alanlarının yoğunluğunu görüntü işleme ve derin öğrenme teknikleriyle takip edebilen bir prototip geliştirmektir.

Sistem sayesinde kişi sayımı, kapasite kontrolü ve geçmiş yoğunluk kayıtlarının incelenmesi tek bir web paneli üzerinden gerçekleştirilebilecektir.

## MVP

İlk sürümde önceden kaydedilmiş video dosyaları üzerinden çalışan bir yoğunluk takip sistemi geliştirilecektir.

Kullanıcı kampüs alanını seçebilecek, video analizi sonucunda kişi sayısı ve yoğunluk bilgileri hesaplanabilecek, sonuçlar PostgreSQL veritabanına kaydedilebilecek ve FastAPI tabanlı web panelinde görüntülenebilecektir.

## Kapsam dahilinde olanlar

- Video dosyalarından insan tespiti ve sayımı
- YOLOv8n ile insan tespiti
- ByteTrack ile kişi takibi
- ROI (İlgi Bölgesi) belirleme
- Bölge içerisindeki kişi sayısının hesaplanması
- Yoğunluk analizi ve ısı haritası oluşturulması
- Alan kapasitesine göre doluluk oranı hesaplanması
- Yoğunluk uyarılarının oluşturulması
- PostgreSQL ile yoğunluk kayıtlarının saklanması
- FastAPI tabanlı web paneli
- Geçmiş yoğunluk kayıtlarının listelenmesi
- Grafik ve CSV raporlama

## Kapsam dışında olanlar

- Gerçek zamanlı kamera bağlantısı
- Birden fazla kameranın eş zamanlı yönetimi
- Yüz tanıma ve kişisel kimlik tespiti
- CrowdHuman veri setiyle modelin yeniden eğitilmesi
- Gelecekteki yoğunluğun tahmin edilmesi
- Mobil uygulama geliştirilmesi

Bu özellikler mevcut dönem projesinin ilk sürümüne dahil edilmemiştir. Bazıları ilerideki sürümlerde değerlendirilebilir.

## Teknik çekirdek

Projenin temel yazılım katkısı, video görüntülerinden elde edilen kişi tespit ve takip sonuçlarının belirlenen ilgi bölgelerine göre değerlendirilmesidir.

Tespit edilen kişilerin takip bilgilerinden yararlanılarak bölgesel kişi sayımı yapılması, yoğunluk ve kapasite durumunun hesaplanması, sonuçların veritabanına kaydedilmesi ve web panelinde raporlanması geliştirilen temel işlevlerdir.

## Başarı ölçütleri

- Sistem desteklenen video dosyalarını analiz edebilmelidir.
- İnsan tespiti ve kişi takibi çalışmalıdır.
- Belirlenen ROI içerisindeki kişi sayısı hesaplanabilmelidir.
- Alan kapasitesine göre doluluk oranı ve uyarı durumu oluşturulmalıdır.
- Analiz sonuçları PostgreSQL veritabanına kaydedilmelidir.
- Web panelinde güncel ve geçmiş yoğunluk bilgileri görüntülenebilmelidir.
- Yoğunluk grafiği seçilen kampüs alanına göre güncellenmelidir.
- CSV raporu indirilebilmelidir.

Başarı, bu işlevlerin test videoları ve tanımlanmış kampüs alanları üzerinde uçtan uca çalışmasıyla değerlendirilecektir. Sayım doğruluğu ve performans ölçümleri ilerleyen testlerde ayrıca değerlendirilebilir.

## Veri / dış bağımlılıklar

- Video verileri: Geliştirme ve test amacıyla kullanılan önceden kaydedilmiş video dosyaları.
- Model verisi: Önceden eğitilmiş YOLOv8n model ağırlıkları.
- Veritabanı: PostgreSQL.
- Video ve görüntü işleme: OpenCV.
- Test videolarının kullanımında gerekli izin ve kullanım koşullarına dikkat edilecektir.
- Veritabanı bağlantı bilgileri ortam değişkenleriyle saklanacak, GitHub üzerinde paylaşılmayacaktır.

## Tahmini teknolojiler / araçlar

- Python: Temel programlama dili.
- OpenCV: Video işleme.
- Ultralytics: YOLOv8n ve ByteTrack kullanımı.
- NumPy: Sayısal işlemler.
- Matplotlib: Görselleştirme.
- FastAPI: Backend ve API geliştirme.
- PostgreSQL: Veritabanı.
- Psycopg: PostgreSQL bağlantısı.
- HTML, CSS ve JavaScript: Web arayüzü.
- Chart.js: Grafik oluşturma.
- Git ve GitHub: Sürüm kontrolü ve proje takibi.
- Visual Studio Code: Geliştirme ortamı.

## Hazır kullanılacak modeller / API'ler / AI araçları

- YOLOv8n: Önceden eğitilmiş insan tespit modeli olarak kullanılmaktadır.
- ByteTrack: Tespit edilen kişilerin video kareleri boyunca takip edilmesi için kullanılmaktadır.
- FastAPI: Web servislerinin geliştirilmesinde kullanılmaktadır.

Geliştirme sürecinde kod açıklama, hata ayıklama ve dokümantasyon hazırlama amacıyla ChatGPT gibi yapay zekâ destekli araçlardan yardım alınabilir. Kodun anlaşılması, kontrol edilmesi ve son kararlar proje geliştiricisinin sorumluluğundadır.

## Temel riskler

- Video kalitesi ve kamera açısı kişi tespitini etkileyebilir. Farklı video örnekleriyle test yapılacaktır.
- Kişilerin birbirini kapatması takip ve sayım sonuçlarını etkileyebilir. Testlerde farklı yoğunluk seviyeleri değerlendirilecektir.
- Bilgisayarın donanım kapasitesi video analiz hızını sınırlayabilir. İlk sürümde daha küçük bir model kullanılmaktadır.
- Video dosyalarının kullanım izinleri ve gizlilik koşulları dikkate alınacaktır.
- Veritabanı bağlantısı veya uygulama hataları kayıt işlemlerini etkileyebilir. Bileşenler ayrı ayrı test edilecektir.

## Açık sorular

- Farklı kamera açıları ve yoğunluk seviyelerinde sayım doğruluğu ne düzeyde olacaktır?
- Sistem farklı çözünürlük ve uzunluktaki videolarda nasıl performans gösterecektir?
- Gelecek sürümde canlı kamera desteği için hangi ek gereksinimler gerekecektir?

Bu sorular testler ve proje geliştirme süreci ilerledikçe değerlendirilecektir.
