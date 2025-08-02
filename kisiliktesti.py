# Kişilik puanları
scores = {
    "akademik": 0,
    "lider": 0,
    "yaratıcı": 0,
    "pratik": 0,
    "rahat": 0
}

def soru(soru_metni, secenekler, etkiler):
    print(f"\n{soru_metni}\n")
    for i, secenek in enumerate(secenekler, 1):
        print(f"{i}. {secenek}")
    secim = input("Seçimin (1-5): ")
    
    if secim in ["1", "2", "3", "4", "5"]:
        secilen = etkiler[int(secim)-1]
        scores[secilen] += 1
    else:
        print("❌ Geçersiz giriş. Rahat kategorisine yazıyorum.")
        scores["rahat"] += 1

def sonucu_goster():
    print("\n🧠 KİŞİLİK ANALİZİN TAMAMLANDI!")
    max_puan = max(scores.values())
    for tip, puan in scores.items():
        if puan == max_puan:
            print(f"\n⭐ En baskın kişilik tipin: {tip.upper()}")
            if tip == "akademik":
                print("📘 Analitik zekanla ön plandasın. Bilgi senin için güç!")
            elif tip == "lider":
                print("🧭 İnisiyatif alırsın. Kriz anında herkes sana bakar.")
            elif tip == "yaratıcı":
                print("🎨 Sınırları sevmiyorsun. Fikirlerinle fark yaratıyorsun.")
            elif tip == "pratik":
                print("🔧 Sorun çözmede ustasın. 'Hadi çöz şunu' dendi mi sen varsın.")
            elif tip == "rahat":
                print("☕ Hayatı fazla ciddiye almıyorsun. Bu da bir yetenek.")
    print("\nDetaylı puanların:", scores)

# Sorular ve etkileri
soru1 = "📅 Bir ekip toplantısında kimse konuşmuyor. Ne yaparsın?"
secenek1 = [
    "Konunun özünü analiz edip öneri sunarım.",
    "İlk konuşan olur, yön veriririm.",
    "Herkesi güldürecek bir espriyle girerim.",
    "Toplantı notlarını çıkarırım, somut öneri sunarım.",
    "Bir şey demem, beklerim geçsin."
]
etki1 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

soru2 = "🧑‍💻 Kodun bir yerinde tuhaf bir bug var. Süre de kısıtlı. Ne yaparsın?"
secenek2 = [
    "Loglara bakarak hata nedenini anlamaya çalışırım.",
    "Ekibi organize ederim, herkes bir yer baksın derim.",
    "Hemen görsel arayüzdeki stil bozukluğuna odaklanırım.",
    "Hemen hatayı bastıracak geçici bir çözüm bulurum.",
    "Beklerim biri çözsün, ben de öğrenirim."
]
etki2 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

soru3 = "🏖️ Tüm günün boş. Ne yaparsın?"
secenek3 = [
    "Kurs, kitap, video... Bilgi kasarım.",
    "Kendime 3 görev koyar, plan yaparım.",
    "Resim/müzik/film gibi bir şey üretirim.",
    "Ufak bir yan proje yaparım.",
    "Tüm gün yatakta takılırım. Hayat kısa."
]
etki3 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

soru4 = "🤔 Biri senin fikrine toplantıda karşı çıktı. Ne yaparsın?"
secenek4 = [
    "Bilimsel kaynaklarla yanıt veririm.",
    "Kibarca yönlendirmeye çalışırım.",
    "“İyi fikir!” deyip başka öneriyle bağlarım.",
    "Önerimi sadeleştirip tekrar sunarım.",
    "Üzülmemek için konuyu kapatırım."
]
etki4 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

soru5 = "🚪 Ofis çıkış saati. Ama hala işin var..."
secenek5 = [
    "Bitiririm, sonra çıkarım. Disiplin iyidir.",
    "İşi ekibe dağıtırım, beraber hallederiz.",
    "Yarım bırakırım, sabah yeni fikirle dönerim.",
    "İşi 15 dakikada çözmenin bir yolunu ararım.",
    "'Yarın hallederim' deyip çıkarım."
]
etki5 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 6
soru6 = "🚗 Sabah ofise geç kaldın, patron kapıda. Ne yaparsın?"
secenek6 = [
    "Trafik verisini analiz ettim, haklıyım.",
    "Benim yüzümden toplantı gecikmesin diyerek hızla girerim.",
    "Zaman da bir illüzyon sonuçta 🌀",
    "Kusura bakmayın, bundan sonra alarmı iki kat kurarım.",
    "Geç kaldıysam yapacak bir şey yok."
]
etki6 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 7
soru7 = "🍕 Öğle yemeği siparişini kimse vermemiş. Ne yaparsın?"
secenek7 = [
    "Kalori-tat-fiyat analiziyle menü hazırlarım.",
    "Herkesin siparişini toplayıp tek seferde veririm.",
    "Menüyü renklendirip emojiyle gruba atarım.",
    "En hızlı, en ucuz seçeneği alırım.",
    "Yan masadaki artanı alırım."
]
etki7 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 8
soru8 = "📦 Yeni bir görev geldi: hiç bilmediğin bir araç kullanılıyor. Ne yaparsın?"
secenek8 = [
    "Belgeleri okur, nasıl çalıştığını öğrenirim.",
    "Hemen bir öğrenme planı çıkarırım.",
    "Arayüzü karıştırır, deneme-yanılmayla öğrenirim.",
    "Stack Overflow’da çözüm ararım.",
    "Benim alanım değilmiş derim."
]
etki8 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 9
soru9 = "🎤 Ofiste küçük bir sunum yapman istendi. Ne yaparsın?"
secenek9 = [
    "Sunumumu veri ve kaynaklarla desteklerim.",
    "Giriş-gelişme-sonuç planı yapar, prova alırım.",
    "Tasarımı ve esprileriyle süslerim.",
    "Yalın ama net anlatırım.",
    "Slaytları kopyala yapıştır, fazla konuşmam."
]
etki9 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 10
soru10 = "🧯 Sunucu çöktü, herkes panikte. Ne yaparsın?"
secenek10 = [
    "Logları tarayıp sorunu tespit etmeye çalışırım.",
    "Hemen görev dağılımı yapar, ortamı sakinleştiririm.",
    "Beklenmedik bir çözüm öneririm.",
    "Daha önce gördüğüm bir komutu denerim.",
    "Ben frontend’çiyim diyerek kenara çekilirim."
]
etki10 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 11
soru11 = "🎨 Boş zaman projesi yapacaksın. Konu ne olur?"
secenek11 = [
    "Bilimsel veri analizi uygulaması",
    "Zaman yönetimi/to-do list aracı",
    "Müzik, sanat, blog...",
    "Otomatik dosya düzenleyici",
    "Proje mi? Dinleniyorum ben."
]
etki11 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 12
soru12 = "📱 Telefonda çok bildirim var. Ne yaparsın?"
secenek12 = [
    "Bilimsel makale ve derslerden gelenleri okurum.",
    "Grup sohbetini kontrol eder, yönlendiririm.",
    "İlham verici tweetleri kaydederim.",
    "İşle ilgili önemli mesajlara hemen cevap veririm.",
    "Okumadan sessize alırım."
]
etki12 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 13
soru13 = "📚 Yeni bir şey öğrenmek istiyorsun. İlk tercihin?"
secenek13 = [
    "Online kurs veya akademik kaynak",
    "Bootcamp / grup eğitimi",
    "YouTube'da yaratıcı şeyler izlemek",
    "Kodu açıp denemek",
    "Hiçbir şey, zaten çok şey biliyorum (!)"
]
etki13 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 14
soru14 = "🧃 Ofiste motivasyonun düştü. Nasıl toparlanırsın?"
secenek14 = [
    "Bir makale okur beynimi açarım.",
    "Ekip içi bir görev alır, liderlik yaparım.",
    "Yeni fikir üretmeye çalışırım.",
    "Liste çıkarıp madde madde ilerlerim.",
    "Mutfakta bisküvi yer, 30 dk. bakarım."
]
etki14 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]

# Soru 15
soru15 = "🧪 Yeni bir fikir geliştirdin. Ekipte paylaşırken ne yaparsın?"
secenek15 = [
    "Önce kaynaklarla desteklerim.",
    "Uygulama planını çıkarır, sunarım.",
    "Demo/prototip bile hazırlarım.",
    "Hızlı çözüm sunar, sonra detay veririm.",
    "Başkasına söyletmeye çalışırım."
]
etki15 = ["akademik", "lider", "yaratıcı", "pratik", "rahat"]


# Oyunu çalıştır
print("🎮 KİŞİLİK TESTİ BAŞLIYOR — HER SORUDA SENİ ANLAMAYA ÇALIŞACAĞIZ.")
soru(soru1, secenek1, etki1)
soru(soru2, secenek2, etki2)
soru(soru3, secenek3, etki3)
soru(soru4, secenek4, etki4)
soru(soru5, secenek5, etki5)
soru(soru6, secenek6, etki6)
soru(soru7, secenek7, etki7)
soru(soru8, secenek8, etki8)
soru(soru9, secenek9, etki9)
soru(soru10, secenek10, etki10)
soru(soru11, secenek11, etki11)
soru(soru12, secenek12, etki12)
soru(soru13, secenek13, etki13)
soru(soru14, secenek14, etki14)
soru(soru15, secenek15, etki15)

sonucu_goster()
