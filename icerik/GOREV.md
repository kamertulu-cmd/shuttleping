# ShuttlePing Instagram — günlük paylaşım talimatı

Hesap: @shuttleping (Instagram işletme hesabı). Dil: Türkçe. Hedef kitle: Türkiye'deki (özellikle Fethiye, Dalaman, Göcek) transfer firmaları.

## Kurallar
- Gönderilerde **fiyat yazılmaz** (kurulum ücreti, transfer başı ücret vb. yok).
- İletişim/demo numarası: **0541 481 98 12** (Kamer). Sistem numarası 0546 590 45 94 tanıtımda kullanılmaz.
- Sadece sistemde gerçekten olan özellikler anlatılır: WhatsApp'tan yazılı/sesli mesajla iş açma; işin şoförlere aynı anda gitmesi, ilk "alırım" diyenin alması; şoföre uygulama gerekmemesi; yolcuya kendi dilinde şoför/araç/plaka ve canlı takip bağlantısı; uçuş takibi ve rötar bildirimi; alıştan 15 dk önce şoföre hatırlatma; web paneli (liste, pano, sürükle-bırak atama); ara duraklı rotalar; işleri tek araçta birleştirme; km'ye göre şoför hak edişi; cari ve raporlar; rol bazlı kullanıcılar (yönetici, operasyon, muhasebe); otel/acente girişi; WhatsApp'tan "yarın kaç işimiz var" gibi sorular; firma verilerinin ayrı tutulması.
- Görsel boyutu 1080×1350 (4:5). Instagram kırpma adımında **Original** seçilir.

## Takvim
`takvim.json` → `baslangic` tarihinden itibaren her gün bir gönderi. Gönderi `no` = (bugün − baslangic) + 1. Görsel `gorseller/NN.jpg`, açıklama `aciklama` alanı.

## 30. günden sonra
Takvim bitince her gün yeni bir gönderi üretilir: `sablon.html` + `render.py` ile (aynı JSON yapısı: tur = baslik | liste | sohbet | adim | soru). Konular dönüşümlü: sorun → özellik → soru → nasıl çalışır → demo çağrısı. Önceki gönderilerle aynı başlık kullanılmaz.
