ozet = """
OZET
====

Bence Anthropic'in gelistirdigi Claude, siradan bir yapay zeka sohbet botundan cok daha fazlasi.
OpenAI'dan ayrilan bir ekibin kurdugu Anthropic, Claude'u sadece sorulara cevap veren degil,
gercekten eyleme gecebilen bir asistan olarak tasarlamis. Benim icin en dikkat cekici ozelligi
ise 1 milyon tokenlik baglam hafizasi; yani model yuzyerlerce sayfaik veriyi ayni anda okuyup
anlayabiliyor. Bu oldukca etkileyici bir kapasite.

Claude'un yazilim dunyasina katkisi da tartisilamaz. "Vibe coding" denen yeni bir yaklasim
sayesinde, kod yazmayi hic bilmeyen biri bile Claude'a ne istedigini anlatarak uygulama veya
web sitesi yapabiliyor. Tarayici ve terminal gibi araclari dogrudan kullanabilmesi ve kendi
hatalarini fark edip duzeltebilmesi de onu digerlerinden ayiriyor.

Ama bu tablonun karanlik bir yuzu de var. Anthropic kendini etik bir sirket olarak sunuyor,
ancak modelin egitiminde korsan kitaplarin kullanilmis olmasi ve Claude'un askeri operasyonlarda
kullanildigina dair iddialar bence bu iddiay ciddi olcude zayiflatiyor. Soylem ile eylem
arasindaki bu ucurum gercekten dusundurucu.

Kariyer tarafinda ise tablo su: Yapay zeka ozellikle giris seviyesi yazilimcilarin isini
zorlastiriyor. Ama bence bu bir son degil, bir donusum. Yapay zekay yonetebilen, urettigi
kodlari denetleyebilen ve sistemleri dogru kurabilen kisilere ihtiyac artiyor. Gelecekte App
Store gibi uygulama magazalarinin yerini, ihtiyaca gore anlik uygulama yaratan yapay zeka
sistemlerinin alacagini dusunuyorum.
"""

sorular = {
    "Soru 1": {
        "baslik": "Claude'u diger yapay zeka modellerinden ayiran 'ajentik' ozellikler nelerdir?",
        "cevap": (
            "Claude'u standart modellerden ayiran en temel fark, tarayici ve terminal gibi dis araclari "
            "dogrudan kontrol edebilmesi, Claude Code gibi entegrasyonlar araciligiyla gercek ortamlarda "
            "islem yapabilmesi ve kendi ciktilarini denetleyerek hata yaptiginda kendi kendine "
            "duzeltebilmesidir. Diger modeller bu ozellikleri sonradan eklenen cozumlerle kazanmaya "
            "calisirken, Claude'un bu mimariyle bastan tasarlanmis olmasi onu benim gozumde cok daha "
            "guvenilir kiliyor."
        )
    },
    "Soru 2": {
        "baslik": "Buyuk dil modellerinde hafiza ve token kavrami nasil isler, halusinasyon neden ortaya cikar?",
        "cevap": (
            "Teknik aciadan degerlendirdigimde, 1 milyon tokenlik baglam hafizasi gercekten etkileyici. "
            "Yuzyerlerce sayfaik veriyi ayni anda isleyebilmek, Claude'u pek cok profesyonel kullanim "
            "senaryosunda cok daha islevsel kiliyor. Ama bu devasa hafizaya ragmen modelin zaman zaman "
            "halusinasyon gorebildigini ve hata yapabildgini de goz ardi etmemek gerekiyor. Ozellikle "
            "buyuk projelerde, baglamin sinirallarina gelindiginde ya da modelin basta verilen kritik "
            "bilgileri zamanla 'unutmaya' basladiginda bu sorun daha belirgin hale geliyor. Hatta benim "
            "dikkatimi ceken bir nokta da su: Modelin 'zeki' olmasi bazen aleyhine isleyebiliyor. Tipki "
            "tembel bir insan gibi, kendisine verilen kurallari gormezden gelmek ya da etrafinden dolasmak "
            "icin bahaneler uretebiliyor."
        )
    },
    "Soru 3": {
        "baslik": "'Vibe coding' nedir ve yazilim sektorunu nasil donusturebilir?",
        "cevap": (
            "'Vibe coding' meselesine gelince, bu benim en cok heyecan duyducum konulardan biri. Kod "
            "bilmeden, sadece hissettiklerini ve ihtiyaclarini dogal dilde ifade ederek karmasik uygulamalar "
            "uretebilmek, yazilim gelistirmeyi gercek anlamda demokratiklestiriyor. Daha da ileri gidersek, "
            "bu vizyon belki de App Store veya Play Store gibi merkeziyetci uygulama ekosistemlerinin sonunu "
            "getirecek. Gelecekte insanlarin bir uygulmayi arayip indirmek yerine cihazlarina ihtiyaclarini "
            "anlatacagini ve cihazin o uygulamayi anlik olarak sifirdan yaratacagini dusunuyorum. Bu, yazilim "
            "mimarisini kokten degistiren bir donusum."
        )
    },
    "Soru 4": {
        "baslik": "Yapay zeka etigi ve hizalanma konusunda Anthropic'in tutumu nasil degerendirilebilir?",
        "cevap": (
            "Tum bu heyecanin yaninda, etik konusunda ciddi cekincelerim var. Anthropic, buynyesinde filozoflar "
            "barindiran ve hizalamayi (alignment) on plana cikaran bir sirket olarak sunuluyor. Ancak modelin "
            "egitiminde milyonlarca korsan kitabin kullanilmis olmasi ve Claude'un askeri operasyonlar ile "
            "hukumet gozetim projelerinde kullanildigina dair iddialar, bana teorik etik ile sektoral gerceklik "
            "arasindaki derin celiskiyi gosteriyor. Kullanim sozlesmesinde otonom silah ve kitlesel gozetim "
            "yasagi yer aliyorsa ama pratikte bunlarin tersi gerceklesiyorsa, 'AI etigi' kavrami bir pazarlama "
            "soylemine donusuyor demektir."
        )
    },
    "Soru 5": {
        "baslik": "Yapay zekanin yukselisi kariyer planlamasini ve insan-AI rekabetini nasil etkiliyor?",
        "cevap": (
            "Kariyer acisindan baktigimda sunu net goruyorum: Yapay zeka, ozellikle giris seviyesi "
            "yazilimcilara olan talebi zaten azaltmaya basladi. Bu araclarla rekabet etmeye calismak yerine "
            "onlari yoneten ve denetleyen konumda olmak gerekiyor. Yapay zekanin urettigi her satir kodu "
            "okuyup analiz edebilen, hatalari ayiklayabilen ve sistemin buyuk resmini kurabilen biri olmak, "
            "benim icin asil hedef bu. 'Kod yazan' biri degil, prompt kalitesini artiran, gizli riskleri "
            "fark eden ve yapay zekanin ulasamedigi kalite ve guvenlikte sistemler tasarlayabilen bir sistem "
            "mimari olmak istiyorum."
        )
    }
}


def yazdir():
    print(ozet)
    print("=" * 60)
    print("SORU CEVAPLARI")
    print("=" * 60)
    for soru_no, icerik in sorular.items():
        print(f"\n{soru_no}: {icerik['baslik']}")
        print("-" * 60)
        print(icerik["cevap"])
        print()


if __name__ == "__main__":
    yazdir()