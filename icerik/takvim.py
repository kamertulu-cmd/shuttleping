# ShuttlePing Instagram — 30 günlük içerik takvimi (Türkçe, fiyat yok)
# tur: baslik | liste | sohbet | adim | soru
import json

H1 = "#transfer #transferfirması #havalimanıtransferi #fethiye #dalaman #göcek #turizm #shuttleping"
H2 = "#vip transfer #otel #acente #şoför #whatsappbusiness #turizmcilik #muğla #shuttleping".replace("#vip transfer", "#viptransfer")
H3 = "#transferhizmeti #airporttransfer #fethiyetransfer #dalamanhavalimanı #turizmsektörü #yazılım #shuttleping"
CTA = "Demo için WhatsApp'tan yazın: 0541 481 98 12"

P = [
  dict(tur="baslik", ust="Transfer firmaları için", baslik="İşi WhatsApp’tan yolla.\nŞoför “alırım” desin.", alt="ShuttlePing ile rezervasyon, şoför dağıtımı ve yolcu bilgilendirme tek yerde.",
       metin="Transfer işi hâlâ WhatsApp gruplarında, defterde, Excel’de mi yürüyor? ShuttlePing, ekibinizin zaten kullandığı WhatsApp’ın üstüne kurulu bir dağıtım sistemi. Siz işi yazarsınız, sistem şoföre gönderir, şoför tek dokunuşla alır.", h=H1),
  dict(tur="liste", ust="Tanıdık geldi mi?", baslik="Bir transfer firmasının\nsıradan bir günü", maddeler=["Gece 02:00’de “uçak rötar yaptı mı?” telefonu", "Aynı işi iki şoför aldı sandı", "Yolcu “şoför nerede?” diye arıyor", "Ay sonunda hak ediş tartışması"],
       metin="Her gün aynı dört sorun. Sebep ekip değil, araç: iş takibi WhatsApp grubunda, mesajların arasında kayboluyor. ShuttlePing bu dört sorunu tek akışta çözüyor. Önümüzdeki günlerde tek tek anlatacağız.", h=H2),
  dict(tur="sohbet", ust="Nasıl çalışır · 1", baslik="İşi bir sesli mesajla açın", mesajlar=[["sen", "🎤 Yarın 09:40 Dalaman’dan iki kişi, Hillside Beach’e. Uçuş PC1170."], ["sp", "✅ İş açıldı: 21 Ara 09:40 · Dalaman Havalimanı → Hillside Beach Club · 2 kişi · PC1170. Şoförlere gönderiyorum."]],
       metin="Yazmakla uğraşmayın. Sesli mesajı ShuttlePing’e atın; tarih, saat, alış ve bırakış yeri, kişi sayısı ve uçuş numarası mesajdan çıkarılır. Siz sadece kontrol edersiniz.", h=H3),
  dict(tur="sohbet", ust="Nasıl çalışır · 2", baslik="Şoför tek dokunuşla alır", mesajlar=[["sp", "🚐 Yeni iş · 21 Ara 09:40\nDalaman Havalimanı → Hillside Beach Club\n2 kişi · PC1170"], ["sofor", "Alırım"], ["sp", "👍 İş sizin. Yolcuya bilginiz gönderildi."]],
       metin="İş, müsait şoförlere aynı anda gider. İlk “alırım” diyen işi alır, diğerlerinin mesajı güncellenir. Kimse aynı işe iki kez gitmez. Şoförün uygulama indirmesine gerek yok; WhatsApp yeterli.", h=H1),
  dict(tur="baslik", ust="Şoförler için", baslik="Uygulama yok.\nŞifre yok.\nSadece WhatsApp.", alt="Şoförünüz yeni bir şey öğrenmek zorunda değil.",
       metin="Yeni bir sisteme geçmenin en zor kısmı şoförlere öğretmektir. ShuttlePing’de öğretilecek bir şey yok: iş WhatsApp’a mesaj olarak gelir, şoför “alırım” der, yolcuyu alınca ve bırakınca tek tuşa basar.", h=H2),
  dict(tur="sohbet", ust="Nasıl çalışır · 3", baslik="Yolcu kimin geleceğini bilir", mesajlar=[["sp", "Hello Sarah! Your driver Mehmet will pick you up at Dalaman Airport.\n🚐 White VW Transporter · 48 ABC 123\n📍 Live tracking: shuttleping.com/t/…"]],
       metin="Şoför işi aldığı anda yolcuya kendi dilinde mesaj gider: şoförün adı, aracı, plakası ve canlı takip bağlantısı. “Şoför nerede?” telefonları biter.", h=H3),
  dict(tur="soru", ust="Size soralım", baslik="Günde kaç transferi\nWhatsApp grubundan\nyönetiyorsunuz?", alt="Yorumlarda yazın: 10’dan az · 10–50 · 50’den fazla",
       metin="Merak ediyoruz: ekibiniz günde kaç işi grup mesajlarıyla takip ediyor? Yorumlara yazın. Sayı arttıkça kaçan iş ve yanlış anlaşılma da artıyor.", h=H1),
  dict(tur="liste", ust="Uçuş takibi", baslik="Uçak rötar yaptığında\nkimseyi aramanıza\ngerek yok", maddeler=["Uçuş numarası işle birlikte kaydedilir", "Rötar olursa şoföre haber gider", "Yeni iniş saati işe yazılır", "Gece telefon trafiği biter"],
       metin="Uçuş numarası girilen her iş takip edilir. Uçak geç kalırsa şoför bilgilendirilir, iş yeni saatle güncellenir. Kimse havalimanında boşuna beklemez.", h=H2),
  dict(tur="adim", ust="Başlamak kolay", baslik="4 adımda sisteme geçiş", adimlar=[["Firma ve şoförler", "Şoför listesi, araçlar ve plakalar girilir."], ["Bölgenin yerleri", "Havalimanı, otel ve mevkiler tanıtılır."], ["Kısa tanıtım", "Ekibinize sistem gösterilir."], ["İlk hafta birlikte", "Gerçek işler sistemden yürür, yanınızdayız."]],
       metin="Kurulumu biz yapıyoruz. Fethiye, Dalaman ve Göcek’teyiz; ilk haftayı yüz yüze geçirebiliyoruz. " + CTA, h=H3),
  dict(tur="baslik", ust="Panel", baslik="Masa başındaysanız\nher şey tek ekranda", alt="Liste, pano, şoför durumu ve raporlar: panel.shuttleping.com",
       metin="Ofisten çalışan ekipler için web paneli var. İşleri liste veya pano olarak görün, şoförü işin üstüne sürükleyin, iş ona atanır ve WhatsApp’tan bildirilir. Küçük firmalar paneli hiç açmadan da çalışabilir.", h=H1),
  dict(tur="liste", ust="Ara duraklı rotalar", baslik="Havalimanı → otel → otel", maddeler=["Bir araçta birden çok bırakış", "Her durakta kim iniyor, yazılı", "Şoför sırayı mesajda görür", "Mesafe kendiliğinden hesaplanır"],
       metin="Aynı uçaktan inen üç aile, üç farklı otel. ShuttlePing’de bunu tek iş olarak açarsınız; duraklar sırayla şoföre gider, mesafe ve hak ediş otomatik hesaplanır.", h=H2),
  dict(tur="baslik", ust="Birleşik araç", baslik="Aynı saatteki işleri\ntek araçta toplayın", alt="Her yolcuya ayrı bilgi, şoföre tek rota.",
       metin="İki ayrı rezervasyon, aynı uçak, yakın oteller. Panelde işleri seçip tek araçta birleştirin. Şoföre tek rota gider, her yolcu kendi bilgisini ayrı ayrı alır. Gerekirse tek tıkla ayırırsınız.", h=H3),
  dict(tur="liste", ust="Hak ediş", baslik="Ay sonu hesap\ntartışmasına son", maddeler=["Her işin mesafesi hesaplanır", "Km’ye göre şoför hak edişi yazılır", "Kim hangi işi yaptı, kayıtlı", "Cari ve raporlar hazır"],
       metin="Ay sonunda “ben 42 iş yaptım” – “hayır 38” tartışması biter. Her iş, şoförü ve mesafesiyle kayıtlıdır. Hak ediş kendiliğinden hesaplanır, rapor tek tıkla çıkar.", h=H1),
  dict(tur="soru", ust="Size soralım", baslik="En çok vakit kaybettiren\nhangisi?", alt="A) Şoför bulmak  B) Rötar takibi\nC) Yolcu aramaları  D) Ay sonu hesap",
       metin="Transfer işinde en çok zamanınızı ne alıyor? Yorumlara harfini yazın, en çok gelen konuyu bir sonraki gönderide anlatalım.", h=H2),
  dict(tur="sohbet", ust="Otel ve acenteler", baslik="Otel, talebini kendisi girer", mesajlar=[["otel", "Yarın 14:00, 3 kişi, otelden Dalaman Havalimanı’na. Oda 214."], ["sp", "✅ Talebiniz alındı. Şoför atanınca bilgisini göndereceğiz."]],
       metin="Çalıştığınız otel ve acentelere kendi girişlerini açın. Talebi kendileri girer, durumunu ve aracı kendileri izler. Siz telefonla not almakla uğraşmazsınız.", h=H3),
  dict(tur="baslik", ust="Roller", baslik="Herkes sadece\nkendi işini görür", alt="Yönetici · Operasyon · Muhasebe · Otel/Acente",
       metin="Operasyon ekibi işleri yönetir, muhasebe cari ve raporları görür, otel kendi taleplerini izler. Her kullanıcı yetkisi kadarını görür; bilgiler karışmaz.", h=H1),
  dict(tur="liste", ust="Neden ShuttlePing?", baslik="Ekibinize yeni\nalışkanlık yok", maddeler=["WhatsApp’ı zaten kullanıyorlar", "Sesli mesajla iş açılıyor", "Şoföre uygulama yok", "Kurulumu biz yapıyoruz"],
       metin="Yeni sistemler genelde ekibe yük olduğu için yarıda kalır. ShuttlePing’de ekibiniz bugün ne yapıyorsa onu yapmaya devam eder; farkı sistemin arkada işi takip etmesidir.", h=H2),
  dict(tur="sohbet", ust="Bilgi her an elinizde", baslik="“Yarın kaç işimiz var?”", mesajlar=[["sen", "Yarın kaç işimiz var?"], ["sp", "Yarın 14 iş var: 11’i atandı, 3’ü şoför bekliyor. İlki 05:30 Dalaman Havalimanı → Ölüdeniz."]],
       metin="Panele girmeden de sorabilirsiniz. WhatsApp’tan “yarın kaç işimiz var?” yazın, özet hemen gelsin. Atanmamış işler en başta görünür.", h=H3),
  dict(tur="baslik", ust="Yerelde yanınızdayız", baslik="Fethiye · Dalaman · Göcek", alt="Kurulum ve ilk hafta yüz yüze.",
       metin="ShuttlePing’i bölgenin transfer firmalarıyla birlikte, onların günlük işini izleyerek geliştirdik. Kurulumu yerinde yapıyor, ilk haftayı sizinle geçiriyoruz. " + CTA, h=H1),
  dict(tur="liste", ust="Gizlilik", baslik="Verileriniz sizin", maddeler=["Her firmanın kayıtları ayrı", "Başka firma sizin işinizi göremez", "Şoför başka firmaya da çalışabilir", "İsterseniz tüm kayıtlarınızı alırsınız"],
       metin="Aynı şoför birden çok firmaya çalışıyor olabilir; sorun değil. Her iş kendi firmasıyla gelir, hesaplar firma firma ayrı tutulur. Sizin kayıtlarınızı sizden başkası görmez.", h=H2),
  dict(tur="adim", ust="Bir transferin yolculuğu", baslik="Mesajdan teslime", adimlar=[["İş açılır", "Sesli mesaj, yazı veya panelden."], ["Şoför alır", "İlk “alırım” diyen işi alır."], ["Yolcu bilgilenir", "Şoför, araç ve takip bağlantısı."], ["Teslim edilir", "Bırakış kaydı, hak ediş yazılır."]],
       metin="Bir işin baştan sona yolculuğu dört adım. Her adım kayıt altında, kimseyi aramadan nerede olduğunu görürsünüz.", h=H3),
  dict(tur="soru", ust="Size soralım", baslik="Şoförleriniz kaç farklı\nWhatsApp grubunda?", alt="Yorumlarda yazın 👇",
       metin="Bir şoför bazen dört beş firmanın grubunda. Mesajlar karışıyor, iş kaçıyor. Sizin şoförleriniz kaç grupta? ShuttlePing’de her iş hangi firmadan geldiğini yazarak gelir.", h=H1),
  dict(tur="baslik", ust="Gece işleri", baslik="05:30 uçuşu için\ngece 02:00’de\nkimseyi uyandırmayın", alt="Hatırlatma ve rötar bilgisi sistemden gider.",
       metin="Sabah erken işler için şoföre önceden hatırlatma gider, uçuş değişirse haber verilir. Gece kimseyi arayıp “yarın unutma” demeniz gerekmez.", h=H2),
  dict(tur="liste", ust="Raporlar", baslik="İşinizi rakamlarla görün", maddeler=["Günlük ve aylık iş sayısı", "Şoför bazında yapılan işler", "Otel ve acente bazında talepler", "Cari: kim ne kadar borçlu"],
       metin="Hangi otel en çok iş gönderiyor, hangi şoför ayda kaç iş yapıyor, hangi acentenin ödemesi bekliyor? Hepsi panelde hazır.", h=H3),
  dict(tur="sohbet", ust="Sorun çıkarsa", baslik="İptal mi oldu?\nTek mesaj yeter", mesajlar=[["sen", "#1084 iptal, yolcu gelmiyor."], ["sp", "❌ #1084 iptal edildi. Şoför Emre’ye bilgi verildi."]],
       metin="Plan değişir; uçak iptal olur, yolcu vazgeçer. İşi iptal ettiğiniz anda şoföre haber gider, iş listeden düşer. Kimse boşuna yola çıkmaz.", h=H1),
  dict(tur="baslik", ust="Kısaca ShuttlePing", baslik="Yazın.\nŞoför alsın.\nYolcu bilsin.", alt="Transfer firmaları için WhatsApp dağıtım sistemi.",
       metin="Üç cümlede ShuttlePing: işi yazın ya da söyleyin, şoför tek dokunuşla alsın, yolcu kimin geleceğini bilsin. Gerisini sistem takip eder. " + CTA, h=H2),
  dict(tur="liste", ust="Sık sorulanlar", baslik="Mesajlar hangi\nnumaradan gelir?", maddeler=["ShuttlePing’in onaylı WhatsApp numarasından", "Her mesajda firmanızın adı yazar", "Şoför kimden iş geldiğini bilir", "Yolcuya kendi dilinde gider"],
       metin="En çok sorulan soru: mesajlar kimden geliyor? ShuttlePing’in onaylı WhatsApp işletme numarasından, firmanızın adıyla. Şoför ve yolcu kimin adına mesaj aldığını bilir.", h=H3),
  dict(tur="baslik", ust="Sezon yaklaşıyor", baslik="Yoğunluk başlamadan\nsisteme geçin", alt="Kış, kurulum ve alışma için en iyi zaman.",
       metin="Sezonun ortasında yeni sisteme geçmek zordur. Kış aylarında kurup ekibi alıştırırsanız yaz geldiğinde her şey hazır olur. " + CTA, h=H1),
  dict(tur="soru", ust="Size soralım", baslik="Yolcularınız en çok\nhangi dili konuşuyor?", alt="İngilizce · Almanca · Rusça · Diğer",
       metin="Yolcuya giden bilgilendirme mesajı yolcunun diline göre gider. Sizin yolcularınız en çok hangi dili konuşuyor? Yorumlara yazın.", h=H2),
  dict(tur="adim", ust="Demo", baslik="10 dakikada görün", adimlar=[["Bize yazın", "WhatsApp: 0541 481 98 12"], ["Gün belirleyelim", "Size uyan saatte."], ["Kendi işinizle deneyin", "Yarınki iki üç transferi girelim."], ["Kararı siz verin", "Şoförün telefonuna düştüğünü görün."]],
       metin="En iyi anlatım kendi işinizle denemektir. Yarın yapacağınız iki üç transferi birlikte sisteme girelim, şoförünüzün telefonuna nasıl düştüğünü görün. " + CTA, h=H3),
]
assert len(P) == 30
for i, p in enumerate(P, 1):
    p["no"] = i
    p["aciklama"] = p.pop("metin") + ("" if CTA in p.get("metin", "") else "")
for p in P:
    if CTA not in p["aciklama"]:
        p["aciklama"] += "\n\n" + CTA
    p["aciklama"] += "\n\n" + p.pop("h")
json.dump({"baslangic": None, "gonderiler": P}, open("takvim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(P))
