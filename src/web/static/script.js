
let yogunlukGrafigi = null;


// Kampus alanlarini getir
async function alanlariGetir() {
    try {
        const cevap = await fetch("/alanlar");

        if (!cevap.ok) {
            throw new Error("Alanlar API yaniti vermedi.");
        }

        const alanlar = await cevap.json();

        const liste = document.getElementById("alanlar-listesi");
        const alanSecimi = document.getElementById("alan-sec");

        // Alan secim kutusunu doldur
        alanSecimi.innerHTML = "";

        alanlar.forEach(alan => {
            const secenek = document.createElement("option");

            secenek.value = alan.alan_id;
            secenek.textContent = alan.alan_adi;

            alanSecimi.appendChild(secenek);
        });

        // Kampus alanlarini ekranda listele
        liste.innerHTML = "";

        alanlar.forEach(alan => {
            const kart = document.createElement("div");

            kart.innerHTML = `
                <h3>${alan.alan_adi}</h3>
                <p>Alan ID: ${alan.alan_id}</p>
                <p>Maksimum Kapasite: ${alan.maksimum_kapasite} kişi</p>
                <p>Konum: ${alan.konum}</p>
            `;

            liste.appendChild(kart);
        });

        // Ilk alanin guncel yogunlugunu getir
        if (alanlar.length > 0) {
            await guncelYogunluguGetir();
        }

    } catch (hata) {
        console.error("Alanlar yuklenemedi:", hata);
    }
}


// Secilen alanin guncel yogunlugunu getir
async function guncelYogunluguGetir() {
    try {
        const alanSecimi = document.getElementById("alan-sec");
        const alanId = alanSecimi.value;

        if (!alanId) {
            return;
        }

        const cevap = await fetch(`/guncel-yogunluk/${alanId}`);

        if (!cevap.ok) {
            throw new Error("API yanit vermedi: " + cevap.status);
        }

        const veri = await cevap.json();

        console.log("Guncel yogunluk verisi:", veri);

        const kisiSayisi = document.getElementById("kisi-sayisi");
        const dolulukOrani = document.getElementById("doluluk-orani");
        const yogunlukSeviyesi = document.getElementById("yogunluk-seviyesi");

        if (!kisiSayisi || !dolulukOrani || !yogunlukSeviyesi) {
            throw new Error("Yogunluk kartlari HTML icinde bulunamadi.");
        }

        // Kayit bulunmuyorsa
        if (veri.mesaj) {
            kisiSayisi.textContent = "-";
            dolulukOrani.textContent = "-";
            yogunlukSeviyesi.textContent = veri.mesaj;
            yogunlukSeviyesi.className = "";
            return;
        }

        // Bilgileri ekrana yaz
        kisiSayisi.textContent = `${veri.kisi_sayisi} kişi`;
        dolulukOrani.textContent = `%${veri.doluluk_orani}`;
        yogunlukSeviyesi.textContent = veri.yogunluk_seviyesi;

        // Yogunluk seviyesine gore renk belirle
        yogunlukSeviyesi.className = "";

        if (
            veri.yogunluk_seviyesi === "Dusuk" ||
            veri.yogunluk_seviyesi === "Düşük"
        ) {
            yogunlukSeviyesi.classList.add("yogunluk-dusuk");

        } else if (veri.yogunluk_seviyesi === "Orta") {
            yogunlukSeviyesi.classList.add("yogunluk-orta");

        } else if (
            veri.yogunluk_seviyesi === "Yuksek" ||
            veri.yogunluk_seviyesi === "Yüksek"
        ) {
            yogunlukSeviyesi.classList.add("yogunluk-yuksek");
        }

    } catch (hata) {
        console.error("Guncel yogunluk yuklenemedi:", hata);
    }
}


// Yogunluk grafigini olustur veya guncelle
function yogunlukGrafiginiGuncelle(kayitlar) {

    const grafikAlani = document.getElementById("yogunluk-grafigi");

    if (!grafikAlani) {
        console.error("Grafik alani HTML icinde bulunamadi.");
        return;
    }

    // Chart.js yuklenmis mi?
    if (typeof Chart === "undefined") {
        console.error("Chart.js kutuphanesi yuklenemedi.");
        return;
    }

    // API kayitlari en yeniden eskiye siraliyor.
    // Grafigin soldan saga kronolojik ilerlemesi icin ters ceviriyoruz.
    const siraliKayitlar = [...kayitlar].reverse();

    const tarihler = siraliKayitlar.map(kayit =>
        new Date(kayit.kayit_tarihi).toLocaleString("tr-TR")
    );

    const kisiSayilari = siraliKayitlar.map(kayit =>
        kayit.kisi_sayisi
    );

    // Onceki grafik varsa kaldir
    if (yogunlukGrafigi !== null) {
        yogunlukGrafigi.destroy();
    }

    // Yeni grafik olustur
    yogunlukGrafigi = new Chart(grafikAlani, {
        type: "line",

        data: {
            labels: tarihler,

            datasets: [{
                label: "Kişi Sayısı",

                data: kisiSayilari,

                borderColor: "#2563eb",
                backgroundColor: "rgba(37, 99, 235, 0.15)",

                borderWidth: 2,

                tension: 0.3,

                fill: true,

                pointRadius: 5
            }]
        },

        options: {
            responsive: true,

            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: "Kişi Sayısı"
                    },

                    ticks: {
                        precision: 0
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: "Kayıt Tarihi"
                    }
                }
            },

            plugins: {
                legend: {
                    display: true
                },

                title: {
                    display: true,
                    text: "Zamana Göre Yoğunluk Değişimi"
                }
            }
        }
    });
}


// Secilen alanin yogunluk gecmisini getir
async function yogunlukGecmisiniGetir() {
    try {
        const alanSecimi = document.getElementById("alan-sec");
        const alanId = Number(alanSecimi.value);

        const liste = document.getElementById("yogunluk-gecmisi");

        if (!alanId) {
            liste.textContent = "Lutfen bir alan secin.";

            yogunlukGrafiginiGuncelle([]);

            return;
        }

        const cevap = await fetch("/yogunluk-gecmisi");

        if (!cevap.ok) {
            throw new Error("Gecmis API yaniti vermedi.");
        }

        const kayitlar = await cevap.json();

        // Kayitlari secilen alana gore filtrele
        const filtrelenmisKayitlar = kayitlar.filter(
            kayit => Number(kayit.alan_id) === alanId
        );

        liste.innerHTML = "";

        if (filtrelenmisKayitlar.length === 0) {
            liste.textContent = "Bu alana ait gecmis kayit bulunmuyor.";

            yogunlukGrafiginiGuncelle([]);

            return;
        }

        filtrelenmisKayitlar.forEach(kayit => {
            const satir = document.createElement("div");

            satir.innerHTML = `
                <p>
                    Tarih: ${new Date(kayit.kayit_tarihi).toLocaleString("tr-TR")}
                    |
                    Kişi: ${kayit.kisi_sayisi}
                    |
                    Doluluk: %${kayit.doluluk_orani}
                    |
                    Seviye: ${kayit.yogunluk_seviyesi}
                </p>
            `;

            liste.appendChild(satir);
        });

        // Secilen alanin grafik verilerini guncelle
        yogunlukGrafiginiGuncelle(filtrelenmisKayitlar);

    } catch (hata) {
        console.error("Yogunluk gecmisi yuklenemedi:", hata);
    }
}


// Sayfa acildiginda tum verileri getir
document.addEventListener("DOMContentLoaded", async function () {

    const alanSecimi = document.getElementById("alan-sec");

    // Once alanlari yukle
    await alanlariGetir();

    // Alanlar yuklendikten sonra gecmisi getir
    await yogunlukGecmisiniGetir();

    // Alan secildiginde bilgileri yenile
    alanSecimi.addEventListener("change", async function () {

        await guncelYogunluguGetir();

        await yogunlukGecmisiniGetir();

    });

});
// CSV raporunu indir
function csvRaporunuIndir() {
    const alanSecimi = document.getElementById("alan-sec");
    const alanId = alanSecimi.value;

    if (!alanId) {
        alert("Lütfen önce bir kampüs alanı seçin.");
        return;
    }

    window.location.href = `/rapor/csv/${alanId}`;
}

// CSV butonuna tiklama olayi
document
    .getElementById("csv-indir")
    .addEventListener("click", csvRaporunuIndir);
