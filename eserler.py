"""Kütüphanenin hazır koleksiyonu. Her eser: ad, yer, şehir, dönem, tek cümle, hikâye, kaynak, Vikipedi sayfası."""

RAFLAR = {
    "muze": ("Müzelerdeki eserler", "Bugün vitrinde duran, yolculuğu bilinen eserler"),
    "yapi": ("Ayaktaki yapılar", "Yüzyıllardır yerinde duran taşlar"),
    "cini": ("Çini, seramik ve çömlek", "Ateşten geçmiş toprak"),
    "hali": ("Halılar", "Düğüm düğüm yazılmış hafıza"),
    "deprem": ("6 Şubat'ın izleri", "Depremde yıkılan ya da ağır hasar alan, sonra ayağa kaldırılan yapılar"),
    "motif": ("Halı ve kilim motifleri", "Dokuyanın söyleyemediği sözler"),
    "cinimotif": ("Çini ve çömlek motifleri", "Fırçayla anlatılan simgeler"),
    "sandik": ("Sandıktan çıkanlar", "Ziyaretçilerin eklediği, uzman onayı bekleyen aile mirasları"),
}


def e(raf, kod, ad, yer, sehir, donem, ozet, hikaye, kaynak="", viki=""):
    return dict(raf=raf, kod=kod, ad=ad, yer=yer, sehir=sehir, donem=donem, ozet=ozet,
                hikaye=hikaye, kaynak=kaynak, viki=viki, durum="Bilinen eser")


ESERLER = [
    e("muze", "kasikci", "Kaşıkçı Elması", "Topkapı Sarayı", "İstanbul", "Osmanlı, 17. yüzyıl",
      "Üç kaşığa satıldığı anlatılan 86 karatlık elmas",
      "Damla biçimindeki bu elmas 86 karat ve çevresini 49 pırlanta sarıyor. Halk arasında anlatılana göre biri "
      "onu çöplükte bulmuş, değerini bilmeden bir kaşıkçıya üç tahta kaşık karşılığında vermiş. Bu bir rivayet: "
      "elmasın saraya nasıl geldiği konusunda birbirinden farklı anlatılar var.",
      "https://kureansiklopedi.com/tr/detay/kasikci-elmasi-94e4d", "Spoonmaker's Diamond"),
    e("muze", "hancer", "Topkapı Hançeri", "Topkapı Sarayı", "İstanbul", "Osmanlı, 1746",
      "Sahibine hiç ulaşamayan hediye",
      "Sultan I. Mahmud, kabzasında iri zümrütler olan bu hançeri İran hükümdarı Nadir Şah'a hediye olarak "
      "yaptırdı. Hediye yoldayken Nadir Şah öldürüldü. Hançer de geri dönüp Topkapı hazinesine girdi.",
      "https://en.wikipedia.org/wiki/Topkap%C4%B1_Dagger", "Topkapı Dagger"),
    e("muze", "lahit", "İskender Lahdi", "İstanbul Arkeoloji Müzeleri", "İstanbul", "MÖ 4. yüzyılın sonu",
      "Adı İskender'in, ama içinde yatan o değil",
      "1887'de Sayda'da, bugünkü Lübnan'da, taş ocağında çalışanlar derin bir kuyunun dibinde mermer lahitler gördü. "
      "Osman Hamdi Bey kazıyı yaptı ve lahdi İstanbul'a getirdi. Adını, kabartmalarında savaşan Büyük İskender'den "
      "alır. Araştırmacılar mezarın Sayda kralı Abdalonymos'a ait olduğunu düşünüyor.",
      "https://www.milliyet.com.tr/arkeoloji/iskender-lahdi-kabartmalarda-sakli-anlamlar-7727487",
      "Alexander Sarcophagus"),
    e("muze", "kades", "Kadeş Antlaşması tableti", "İstanbul Arkeoloji Müzeleri", "İstanbul", "MÖ 13. yüzyıl",
      "Hititlerle Mısır'ın barış sözü",
      "Hititler ile Mısırlılar Kadeş'te savaştı, yıllar sonra barış yaptı. Antlaşmanın asıl metni gümüş levhalara "
      "yazılmıştı, o levhalar bugüne kadar bulunamadı. Biz antlaşmayı Hitit başkenti Hattuşa'da çıkan kil "
      "kopyalardan biliyoruz. Kaybolan bir eseri kopyası yaşatmış oldu.",
      "https://artsandculture.google.com/asset/the-kadesh-treaty/twHd3aD_Ds-YYA?hl=tr",
      "Egyptian–Hittite peace treaty"),
    e("muze", "cingene", "Çingene Kızı mozaiği", "Zeugma Mozaik Müzesi", "Gaziantep", "Roma dönemi",
      "Parçaları 58 yıl sonra evine döndü",
      "Zeugma'daki bu mozaiğin kime ait olduğu bilinmiyor, adını saçından ve küpesinden aldı. Çevresindeki parçalar "
      "1960'larda kaçak kazıyla yurt dışına götürüldü. 12 parçanın ABD'de bir üniversitede sergilendiği anlaşıldı ve "
      "Kasım 2018'de geri geldi. Sonradan 13. parça da iade edildi.",
      "https://www.haberturk.com/cingene-kizi-mozaigine-ziyaretci-akini-2253886"),
    e("muze", "karun", "Kanatlı Denizatı Broşu", "Uşak Arkeoloji Müzesi", "Uşak", "Lidya dönemi",
      "İki kez kaçırıldı, iki kez döndü",
      "Karun Hazinesi'nin en ünlü parçası. 1960'larda kaçak kazıyla bulunup New York'taki Metropolitan Müzesi'ne "
      "satıldı, 1993'te hazineyle birlikte geri alındı. 2005'te bu kez müzeden çalındı ve yerine sahtesi kondu. "
      "2012'de Almanya'da bulundu, 2013'te Türkiye'ye döndü.\n\nWikimedia'daki açıklamasına göre buradaki fotoğraf, "
      "müzeye konan o sahte broşun fotoğrafı.",
      "https://www.ntv.com.tr/turkiye/karunun-en-degerli-hazinesi-turkiyede,TQ0WGsxobU616RP8pjvJ-A", "Karun Treasure"),
    e("muze", "kurs", "Alacahöyük Güneş Kursu", "Anadolu Medeniyetleri Müzesi", "Ankara", "MÖ 3. binyılın ikinci yarısı",
      "Hitit diye bilinir, Hititlerden eskidir",
      "Alacahöyük'teki kral mezarlarında, ölünün yanına bırakılmış tunç kurslar bulundu. Dinî törenlerde "
      "kullanıldıkları düşünülüyor. Herkes “Hitit güneşi” dese de mezarlar Hititlerden önceki Hatti dönemine ait.",
      "https://artsandculture.google.com/story/gQUBKKKj6nJw3g"),
    e("muze", "tanrica", "Çatalhöyük'ün oturan kadını", "Anadolu Medeniyetleri Müzesi", "Ankara", "MÖ 6000 dolayları",
      "Avuç içi kadar, sekiz bin yaşında",
      "Pişmiş toprak bir kadın, iki yanındaki yırtıcı hayvanlara yaslanarak oturuyor. Çatalhöyük kazılarında bulundu. "
      "Uzun süre “Ana Tanrıça” diye anlatıldı. Bugün bazı araştırmacılar onun saygın, yaşlı bir kadın olabileceğini de söylüyor.",
      "https://en.wikipedia.org/wiki/Museum_of_Anatolian_Civilizations", "Seated Woman of Çatalhöyük"),
    e("muze", "herakles", "Yorgun Herakles", "Antalya Müzesi", "Antalya", "Roma dönemi",
      "Üstü Amerika'da, altı Antalya'da kalmıştı",
      "1980'de Perge kazısında heykelin yalnızca alt yarısı bulundu. Üst yarısı kaçırılmıştı ve Boston'daki müzedeydi. "
      "1992'de alçı kalıplar yan yana getirildi, iki yarı birbirine oturdu. Üst yarı 2011'de Türkiye'ye döndü ve heykel tamamlandı.",
      "https://traffickingculture.org/encyclopedia/case-studies/weary-herakles/"),
    e("muze", "piri", "Piri Reis Haritası", "Topkapı Sarayı", "İstanbul", "Osmanlı, 1513",
      "Dört yüz yıl sarayda unutulan dünya haritası",
      "Osmanlı denizcisi Piri Reis bu dünya haritasını 1513'te çizdi. Sonra harita unutuldu. 1929'da Topkapı Sarayı "
      "müzeye dönüştürülürken bir parçası yeniden bulundu. Elimizdeki parçada Amerika kıyıları, Avrupa ve Afrika'nın "
      "batısı görünüyor. Kalan kısmı kayıp.",
      "https://en.wikipedia.org/wiki/Piri_Reis_map", "Piri Reis map"),
    e("muze", "kaplumbaga", "Kaplumbağa Terbiyecisi", "Pera Müzesi", "İstanbul", "Osman Hamdi Bey, 1906",
      "Zorla değil, müzikle eğitmek",
      "Elinde ney tutan bir derviş, yerdeki kaplumbağalara bakıyor. Ağır kabuklu hayvanları zorla değil sanatla "
      "eğitmeye çalıştığı, ressamın toplumu değiştirmenin sabır istediğini anlattığı söylenir. Osman Hamdi Bey aynı "
      "zamanda İskender Lahdi'ni İstanbul'a getiren kişidir.",
      "https://artsandculture.google.com/asset/3AFvsWCD87FIWg", "The Tortoise Trainer"),
    e("muze", "balikligol", "Balıklıgöl Heykeli", "Şanlıurfa Müzesi", "Şanlıurfa", "MÖ 9500 dolayları",
      "Bilinen en eski insan boyundaki heykel",
      "1993'te Şanlıurfa'nın ortasında bir yol çalışması sırasında çıktı. Yaklaşık 1,80 metre boyunda, gözleri siyah "
      "taştan. İlk başta ne olduğu anlaşılamadı. Göbeklitepe'de benzerleri çıkınca yaşı belli oldu: yaklaşık 11.500 yıl.",
      "https://www.milliyet.com.tr/arkeoloji/tas-tepelerde-fallik-sembolizm-7555801", "Urfa Man"),

    e("muze", "uluburun", "Uluburun Batığı", "Bodrum Sualtı Arkeoloji Müzesi", "Muğla", "MÖ 14. yüzyıl",
      "Sünger ararken bulunan 3300 yıllık gemi",
      "1982'de sünger avcısı Mehmet Çakır, Kaş açıklarında dipte “kulaklı metal bisküviler” gördüğünü anlattı. Gördüğü, "
      "Tunç Çağı'ndan kalma bakır külçelerdi. Kazı on yıl sürdü. Gemiden farklı uygarlıklara ait külçeler, cam ve "
      "fildişi çıktı, o çağın deniz ticareti böyle anlaşıldı.",
      "https://www.haberturk.com/uluburun-batigi-na-yogun-ilgi-3255226", "Uluburun shipwreck"),
    e("muze", "sfenks", "Boğazköy Sfenksi", "Boğazköy Müzesi", "Çorum", "Hitit, MÖ 2. binyıl",
      "Onarıma gitti, 94 yıl sonra döndü",
      "Hitit başkenti Hattuşa'nın kapısını bekleyen iki sfenksten biri. 1917'de onarım için Berlin'e gönderildi. Eşi "
      "geri geldi, o kaldı. Uzun görüşmelerden sonra 2011'de Türkiye'ye döndü ve bulunduğu topraklarda sergilendi.",
      "https://www.haberturk.com/almanya-dan-iade-edilen-bogazkoy-sfenksi-binlerce-ziyaretci-agirladi-3539028"),
    e("muze", "truva", "Truva altınları", "Troya Müzesi", "Çanakkale", "MÖ 2400 dolayları",
      "24 parça takı, uzun bir ayrılık",
      "Küpe, kolye ve iğnelerden oluşan 24 parça altın takı 1966'da bir antikacıdan ABD'deki Penn Müzesi'ne satıldı. "
      "Araştırmalar Truva bölgesini gösterdi. 2012'de süresiz ödünç anlaşmasıyla Türkiye'ye geldi, bugün Troya "
      "Müzesi'nde. Truva'nın başka hazineleri hâlâ yurt dışında.",
      "https://www.dailysabah.com/arts/turkiyes-troy-museum-displays-trojan-womens-jewelry/news"),

    e("yapi", "celsus", "Celsus Kütüphanesi", "Efes", "İzmir", "Roma, 2. yüzyıl",
      "Altında babasının yattığı kütüphane",
      "Aquila bu kütüphaneyi Efes'te babası Celsus'un anısına yaptırdı. Celsus kütüphanenin altına gömüldü, yani "
      "burası hem kütüphane hem anıt mezar. 12 bin rulo aldığı söylenir. Yüzyıllarca yıkık kaldı, ön cephesi "
      "1970-1978 arasında yeniden ayağa kaldırıldı.",
      "https://www.worldhistory.org/trans/tr/1-11082/celsus-kutuphanesi/", "Library of Celsus"),
    e("yapi", "gobekli", "Göbeklitepe", "Göbeklitepe", "Şanlıurfa", "MÖ 9500 dolayları",
      "Tarımdan önce, avcıların buluşma yeri",
      "T biçimindeki dev taşların üstünde tilkiler, akrepler ve kuşlar oyulu. Bunları yapanlar henüz tarıma geçmemiş "
      "avcı toplayıcılardı. Bu yüzden Göbeklitepe, insanlık tarihine bakışımızı değiştirdi. 2018'de UNESCO Dünya "
      "Mirası Listesi'ne girdi.",
      "https://www.dailysabah.com/life/travel/world-heritage-in-turkey-gobeklitepe-the-birthplace-of-human-civilizations",
      "Göbekli Tepe"),
    e("yapi", "nemrut", "Nemrut Dağı heykelleri", "Nemrut Dağı", "Adıyaman", "Kommagene, MÖ 1. yüzyıl",
      "Dağın tepesinde tanrılarla oturan kral",
      "Kommagene Kralı I. Antiokhos, mezarını bir dağın tepesine yaptırdı ve kendi heykelini tanrıların yanına oturttu. "
      "Heykellerin başları zamanla yere düştü, bugün gövdelerinin önünde duruyor. 1987'den beri UNESCO Dünya Mirası.",
      "https://ktb.gov.tr/EN-120287/turkiye-on-the-world-heritage-list.html", "Mount Nemrut"),
    e("yapi", "divrigi", "Divriği Ulu Camii ve Darüşşifası", "Divriği", "Sivas", "Mengücekliler, 1228",
      "Bir duvarın iki yanı: ibadet ve şifa",
      "Ahmet Şah camiyi, Turan Melek bitişiğindeki hastaneyi yaptırdı. Mimar Ahlatlı Hürremşah kapıları öyle ince "
      "oydu ki taş dantele benziyor. 1985'te, Türkiye'den UNESCO Dünya Mirası Listesi'ne giren ilk yerlerden biri oldu.",
      "https://www.haberturk.com/turkiye-nin-benzersiz-dunya-mirasi-2886919", "Divriği Great Mosque and Hospital"),
    e("yapi", "malabadi", "Malabadi Köprüsü", "Silvan", "Diyarbakır", "Artuklular, 1147",
      "İçinde yolcu odası olan köprü",
      "Artuklu hükümdarı Timurtaş 1147'de Batman Çayı üzerine yaptırdı. Tek kemeri yaklaşık 40 metre açılıyor, taş "
      "köprüler arasında dünyanın en genişlerinden. Kemerin iki yanında kervan yolcularının sığındığı odalar var.",
      "https://www.milliyet.com.tr/galeri/tarihi-koprunun-yanina-sonradan-insa-edilen-koprunun-kaldirilmasini-istiyorlar-6621621",
      "Malabadi Bridge"),
    e("yapi", "edebali", "Şeyh Edebali Türbesi", "Merkez", "Bilecik", "Osmanlı, 14. yüzyıl",
      "Osman Gazi'nin rüyasını yorumlayan şeyh",
      "Anlatılana göre Osman Gazi rüyasında, Şeyh Edebali'den çıkan ayın kendi göğsüne girdiğini, oradan büyüyen "
      "çınarın dallarının dünyayı sardığını gördü. Edebali bunu bir devletin kuruluşuna yordu. Türbenin yapım tarihi "
      "kesin bilinmiyor, Orhan Gazi döneminden olduğu kabul ediliyor.",
      "https://www.haberler.com/seyh-edebali-turbesi-ne-ilgi-artiyor-10534009-haberi/"),

    e("yapi", "selimiye", "Selimiye Camii", "Merkez", "Edirne", "Mimar Sinan, 1575",
      "Ustanın “ustalık eserim” dediği cami",
      "Mimar Sinan bu camiyi 80 yaşını geçmişken bitirdi ve “ustalık eserim” dedi. İçerideki bir sütunda ters duran "
      "küçük bir lale var. Rivayete göre arsanın sahibi, lale bahçesini satmaya zor razı olmuş, Sinan da onun tersliğini "
      "ters laleyle anlatmış. 2011'den beri UNESCO Dünya Mirası.",
      "https://www.haberturk.com/turkiye-nin-dunya-mirasi-viii-2887897", "Selimiye Mosque, Edirne"),
    e("yapi", "ishakpasa", "İshak Paşa Sarayı", "Doğubayazıt", "Ağrı", "Osmanlı, 1685-1784",
      "Yapımı 99 yıl süren saray",
      "Ovaya bakan bir tepede, 1685'te Çolak Abdi Paşa başlattı, 1784'te II. İshak Paşa bitirdi. Başlayan bitişini "
      "göremedi. İçinde cami, hamam ve harem var. Taş duvarların içindeki boşlukların bir ısıtma sistemi olduğu düşünülüyor.",
      "https://www.yeniasir.com.tr/cumartesi/2025/11/22/yapimi-99-yil-surdu-ishak-pasa-sarayinin-carpici-hikayesi",
      "Ishak Pasha Palace"),
    e("yapi", "aspendos", "Aspendos Tiyatrosu", "Serik", "Antalya", "Roma, 2. yüzyıl",
      "Fısıltının en üst sıraya ulaştığı yer",
      "Mimar Zenon yaptı, antik dünyanın en iyi korunan tiyatrolarından. Efsaneye göre kral kızını şehre en yararlı eseri "
      "yapana verecekmiş. Biri su kemerlerini, biri tiyatroyu yapmış. Kral sahneden gelen sesi en üstten duyunca "
      "kararını tiyatrodan yana vermiş.",
      "https://www.turkishmuseums.com/blog/detail/the-duel-of-two-architects-a-legend-of-aspendos/10043/4",
      "Roman Theatre of Aspendos"),
    e("yapi", "ani", "Ani Ören Yeri", "Arpaçay", "Kars", "Orta Çağ",
      "Bir zamanlar 1001 kiliseli şehir",
      "Türkiye-Ermenistan sınırında, uçurumun kenarında boş bir şehir. 961-1045 arasında Ermeni Bagratuni krallığının "
      "başkentiydi, sonra Selçuklular geldi. Kiliselerle camiler yan yana duruyor. Katedralinin mimarı Trdat, "
      "depremde zarar gören Ayasofya'nın kubbesini de onarmıştı. 2016'da UNESCO listesine girdi.",
      "https://www.ntv.com.tr/sanat/medeniyetler-besigi-ani-unesco-ile-sahlandi,-uSSKRKd6U-n7ezQpbGVpg", "Ani"),
    e("yapi", "zeynelbey", "Zeynel Bey Türbesi", "Hasankeyf", "Batman", "Akkoyunlular, 15. yüzyıl",
      "Tekerleklerin üstünde yürüyen türbe",
      "Akkoyunlu hükümdarı Uzun Hasan, savaşta ölen oğlu Zeynel Bey için yaptırdı. Ilısu Barajı'nın suları altında "
      "kalacaktı. 12 Mayıs 2017'de 1100 tonluk türbe tek parça hâlinde tekerlekli bir araca yüklendi ve yaklaşık 2 "
      "kilometre ötedeki yeni yerine taşındı.",
      "https://www.haberturk.com/hasankeyf-te-552-yillik-zeynel-bey-turbesi-turistlerin-ugrak-noktalarindan-3837248",
      "Zeynel Bey Mausoleum"),

    e("cini", "iznik", "İznik çinileri", "İznik", "Bursa", "Osmanlı, 16. yüzyıl",
      "Kabarık mercan kırmızısının ustaları",
      "16. yüzyılda saray nakkaşları deseni çizer, İznik ustaları çiniye işlerdi. Lale, karanfil, gül ve sümbül beyaz "
      "zemine lacivert, firuze ve yeşille boyanır, üstüne saydam sır çekilip fırına verilirdi.\n\n"
      "En ünlü rengi, parmakla dokununca kabarıklığı hissedilen mercan kırmızısıdır. Bu ton yalnızca 16. yüzyılın ikinci "
      "yarısında görülür. Sipariş azalıp atölyeler kapanınca o kırmızı da kayboldu, çiniciliğin merkezi Kütahya'ya geçti.",
      "https://core.ac.uk/download/481568835.pdf", "Iznik pottery"),
    e("cini", "rustempasa", "Rüstem Paşa Camii çinileri", "Eminönü", "İstanbul", "Mimar Sinan, 1561",
      "66 farklı lale, hepsi tek camide",
      "Küçük bir cami, ama duvarları baştan başa İznik çinisi. Bir araştırma burada 66 farklı lale ve 45 farklı karanfil "
      "saydı. Kırmızı, çiçeklerin ortasında ve yapraklarda kabartma gibi durur.\n\n"
      "Bu duvarlardan ve Sultanahmet Camii'nden çalınan iki 16. yüzyıl çinisi yıllar sonra yurt dışında bulundu ve "
      "2026'da Türkiye'ye geri getirildi.",
      "https://acikbilim.yok.gov.tr/handle/20.500.12812/615199", "Rüstem Pasha Mosque"),
    e("cini", "kubadabad", "Kubadabad Sarayı çinileri", "Karatay Çini Eserler Müzesi", "Konya", "Selçuklu, 13. yüzyıl",
      "Bir sarayın duvarındaki masal hayvanları",
      "Beyşehir Gölü kıyısındaki Selçuklu sarayının duvarları sekiz köşeli yıldız çinilerle kaplıydı. Üstlerinde bağdaş "
      "kurmuş insanlar, tavus kuşları, çift başlı kartallar ve kadın başlı kuşlar olan sirenler var.\n\n"
      "Saray yüzyıllarca toprak altında kaldı, 1949'da bulundu. Çiniler bugün Konya'da, Karatay Medresesi'nde sergileniyor.",
      "https://dergipark.org.tr/tr/pub/kdeniz/article/1021759", "Kubadabad Palace"),
    e("cini", "karatay", "Karatay Medresesi", "Karatay", "Konya", "Selçuklu, 1251",
      "Kubbesi çiniden bir gökyüzü",
      "Selçuklu veziri Celaleddin Karatay yaptırdı. Avlusunu örten kubbe, koyu mavi ve firuze çinilerle yıldızlı bir "
      "gökyüzünü andırır.\n\n19. yüzyıl sonunda terk edildi. 1954'te onarıldı, 1955'te çini müzesi olarak açıldı. "
      "Yani çinileri, çiniden bir yapının içinde görüyorsun.",
      "https://islamansiklopedisi.org.tr/karatay-medresesi", "Karatay Madrasa"),
    e("cini", "kutahya", "Kütahya çinileri", "Merkez", "Kütahya", "Osmanlı'dan bugüne",
      "Saraya değil, halka çalışan ustalar",
      "İznik saraya çalışırken Kütahya halkın fincanını, tabağını yapıyordu. Bu yüzden saray siparişleri kesilince İznik "
      "sustu, Kütahya yaşadı.\n\n"
      "1766'da fincancı ustaları ile kalfaları ücretler üzerine kadı önünde anlaştı. Buna sık sık “tarihin ilk toplu iş "
      "sözleşmesi” denir, ama araştırmacılar bu iddianın doğru olmadığını söylüyor.",
      "https://dergipark.org.tr/tr/pub/ct/article/1155013", "Kütahya ware"),
    e("cini", "avanos", "Avanos çömlekçiliği", "Avanos", "Nevşehir", "Hititlerden bugüne",
      "Yolu çömlek kırığından bulunan kasaba",
      "Çamurunu Kızılırmak'ın eski yataklarından alır, kırmızısı topraktaki demirden gelir. Çömlekçiliğin burada "
      "Hititlerden beri sürdüğü kabul ediliyor.\n\n"
      "Avanoslular kervanlarla Adana'ya kadar gider, çömleği içi dolusu tahılla takas ederdi. Yolda kırılanlar kenara "
      "atılırdı. “Kör bile bilir Avanos'un yolunu, çanak çömlek kırığından” sözü buradan kalmadır.",
      "https://ci.turkpatent.gov.tr/Files/GeographicalSigns/293.pdf", "Avanos"),
    e("cini", "hacilar", "Hacılar boyalı çanakları", "Anadolu Medeniyetleri Müzesi", "Ankara", "MÖ 6. binyıl dolayları",
      "Kilim desenlerinin en eski akrabası",
      "Burdur'daki Hacılar'da insanlar çömleği tek renk bırakmaktan vazgeçip boyamaya başladı. Krem zemine kırmızı "
      "boyayla geometrik desenler ve boğa başları çizdiler, sonra parlattılar.\n\n"
      "Müze, bu desenleri bugünkü kilim motiflerinin bilinen en eski örnekleri olarak tanıtıyor.",
      "https://artsandculture.google.com/story/gQUBKKKj6nJw3g", "Hacilar"),
    e("cini", "inandik", "İnandık Vazosu", "Anadolu Medeniyetleri Müzesi", "Ankara", "Hitit, MÖ 1600 dolayları",
      "Üstünde bir düğün yaşanan vazo",
      "Çankırı'da 1966'da bulunan bu büyük vazo aşağıdan yukarıya çizgi roman gibi okunur. Kabartmalarda yemek "
      "hazırlanır, çalgıcılar çalar, boğa kurban edilir, akrobatlar takla atar ve kutsal bir evlilik töreni yapılır.\n\n"
      "Hititlerin nasıl eğlendiğini, ne çaldığını ve nasıl tören yaptığını gösteren en canlı belgelerden biri.",
      "https://kureansiklopedi.com/tr/detay/inandik-vazosu-b3f49"),

    e("hali", "konyahali", "Konya Selçuklu halıları", "Türk ve İslam Eserleri Müzesi", "İstanbul", "Selçuklu, 13. yüzyıl",
      "Yüzlerce halının altında fark edilen sekiz hazine",
      "Konya Alaeddin Camii'nde yüzyıllar boyunca halılar serilip durdu. 1905'te, üstüne basılan bu halıların sekizinin "
      "Selçuklu'dan kaldığı fark edildi: üçü bütün, beşi parça.\n\n"
      "Kenarlarında iri yazıya benzeyen kufi süslemeler, ortalarında geometriye dönüşmüş bitkiler var. Bugün halı "
      "tarihinin baş eserleri sayılıyorlar. Kimse fark etmese eskiyip atılabilirlerdi.",
      "https://dergipark.org.tr/tr/download/article-file/285686"),
    e("hali", "usak", "Uşak halıları", "Merkez", "Uşak", "Osmanlı, 16. yüzyıl",
      "Avrupalı ressamların tablolarındaki halı",
      "16. yüzyılda Uşak'ta madalyonlu ve yıldızlı büyük halılar dokundu. Türk halı sanatının Selçuklulardan sonraki ikinci "
      "parlak dönemi bu halılarla başladı.\n\n"
      "Batı Anadolu halıları Avrupa'ya satılınca ressamlar onları masa örtüsü gibi resmetti. Bir halı tipi bugün hâlâ "
      "ressam Holbein'ın adıyla anılıyor.",
      "https://artsandculture.google.com/story/0AXRPF7xZCaWnQ", "Ushak carpet"),
    e("hali", "hereke", "Hereke halıları", "Hereke", "Kocaeli", "Osmanlı, 1843'ten sonra",
      "Sarayların zeminine dokunan bahçeler",
      "1843'te kurulan Hereke atölyeleri, İstanbul'da yükselen yeni sarayların kumaşını ve halısını dokudu. İran "
      "halılarından ve dönemin Avrupa süslemesinden esinlenen dev taban halıları yaptılar.\n\n"
      "Ustaların bir kısmı sonradan Kumkapı'da kendi atölyelerini açtı ve bu incelik oradan da yayıldı.",
      "https://dergipark.org.tr/en/download/article-file/3236886", "Hereke carpet"),

    e("deprem", "habib", "Habib-i Neccar Camii", "Antakya", "Hatay", "6 Şubat 2023'te yıkıldı",
      "1055 gün sonra yeniden açıldı",
      "Neccar, Arapçada marangoz demek. Rivayete göre Antakyalı marangoz Habib, Hz. İsa'nın elçilerine inandığı için "
      "öldürüldü. Kur'an'da Yasin Suresi'nde anlatılan kişinin o olduğu kabul edilir. Türbesi caminin dört metre altında.\n\n"
      "Cami 638'de, Antakya'nın fethinden sonra yapıldı ve Anadolu'nun ilk camisi sayılır. Şehir el değiştirdikçe o da "
      "değişti: Bizans ve Haçlılar kiliseye, Selçuklular ve Memlükler yeniden camiye çevirdi. 19. yüzyıl ortasındaki "
      "depremde yıkıldı, Sultan Abdülmecid yeniden yaptırdı.\n\n"
      "6 Şubat 2023'te bir kez daha yıkıldı. 28 yıllık imamı o günü “Evimi değil, camimi merak ettim” diye anlatıyor. "
      "Aslına uygun yapılan cami 1055 gün sonra, 27 Aralık 2025'te açıldı.",
      "https://www.trthaber.com/haber/turkiye/murat-kurum-habib-i-neccar-camii-antakyanin-kalbi-933161.html",
      "Habib-i Nejjar Mosque"),
    e("deprem", "antepkale", "Gaziantep Kalesi", "Şahinbey", "Gaziantep", "6 Şubat 2023'te ağır hasar aldı",
      "Düşen taşları tek tek numaralandı",
      "Kale, altı bin yıl öncesine uzanan bir höyüğün üstünde duruyor. Romalılar 2. ve 3. yüzyıllarda buraya bir "
      "gözetleme kulesi yaptı. Bugünkü biçimini 6. yüzyılda, “kaleler mimarı” diye anılan Bizans İmparatoru Justinianos "
      "verdi. Memlükler, Dulkadiroğulları ve Osmanlılar onardı. Evliya Çelebi 36 burcundan söz eder, bugün 12'si görülüyor.\n\n"
      "Halk ona Kala-i Füsus, yani yüzük kalesi de der. Anlatılana göre kaleyi yaptıran zengin hanım, para yetmeyince "
      "çok değerli yüzüğünü satmış. Kalenin içi, şehrin 1920'deki savunmasını anlatan müze olarak kullanılıyordu.\n\n"
      "6 Şubat depreminde burçları ve duvarları yamaçtan aşağı döküldü. Uzmanlar düşen taşları tek tek toplayıp "
      "numaralandırdı, temeli güçlendirdi. Yaklaşık iki buçuk yıl süren onarım tamamlandı.",
      "https://www.arkeolojikhaber.com/haber-gaziantep-kalesi-restorasyonu-tamamlandi-43040/", "Gaziantep Castle"),
    e("deprem", "malatya", "Malatya Yeni Cami", "Battalgazi", "Malatya", "6 Şubat 2023'te yıkıldı",
      "Şehrin simgesi Aralık 2026'da geri döndü",
      "Yerindeki ilk camiyi 1843'te Hocazade Hacı Yusuf yaptırdı. O cami yıkılınca 1893'te yenisine başlandı, daha "
      "bitmeden 3 Mart 1894'teki “Büyük Zelzele” onu da yıktı. Halkın yardımı ve Sultan II. Abdülhamid'in desteğiyle "
      "1912'de tamamlandı. Malatyalılar ona yeni anlamında “Teze Cami” dedi.\n\n"
      "1964 ve 2020 depremlerinde hasar aldı, her seferinde onarıldı. 6 Şubat 2023'te kubbesi ve minareleri çöktü, "
      "ayakta yalnızca dış duvarları kaldı.\n\n"
      "Temeli beton kazıklarla güçlendirilerek aslına uygun yeniden yapıldı. 15 Aralık 2026'da ibadete açıldı. "
      "Depremin defalarca yıktığı, halkın her seferinde yeniden kurduğu bir cami.",
      "https://www.mihraphaber.com/haber/29344684/malatyada-yeni-camii-depremin-ardindan-yeniden-ibadete-acildi",
      "New Mosque, Malatya"),

    e("motif", "elibelinde", "Elibelinde motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Annelik ve bereket",
      "Ellerini beline koymuş bir kadını gösterir. Anneliği, doğurganlığı, uğuru ve kısmeti anlatır. Dokuyan kadınlar "
      "söyleyemediklerini ilmekle yazmış.", "https://en.wikipedia.org/wiki/Kilim_motifs"),
    e("motif", "goz", "Göz motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Nazara karşı dokunan bakış",
      "Kötü bakışın ancak başka bir gözle durdurulabileceğine inanılırdı. Bu yüzden kilime göz dokunur, evi ve "
      "sahibini nazardan koruduğu düşünülürdü.", "https://en.wikipedia.org/wiki/Kilim_motifs"),
    e("motif", "kocboynuzu", "Koçboynuzu motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Güç, yiğitlik ve bolluk",
      "Elibelinde kadını anlatıyorsa koçboynuzu erkeği anlatır: güç, kahramanlık ve bereket. İkisi yan yana dokununca "
      "“bereket” motifi doğar.\n\nBu motifi Anıtkabir'in süslemelerinde de görebilirsin.",
      "https://dergipark.org.tr/en/download/article-file/702729"),
    e("motif", "hayatagaci", "Hayat ağacı motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Ölümsüzlük isteği",
      "Kökü toprakta, dalları gökte bir ağaç. Yer ile gök arasındaki bağı, doğumu, ölümü ve yeniden doğuşu anlatır. "
      "Bazı kilimlerde servi, bazılarında nar ya da asma olur.",
      "https://en.wikipedia.org/wiki/Kilim_motifs"),
    e("motif", "akrep", "Akrep motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Korkulanı dokuyup uzak tutmak",
      "Akrepten korkan insan onu kilime dokurdu. Resmi evde olunca kendisinin gelmeyeceğine, kötülüğün de uzak "
      "duracağına inanılırdı.",
      "https://www.yeniankara.com.tr/guncel/turk-geleneklerine-gore-hali-kilim-motifleri-ne-anlatiyor-170912"),
    e("motif", "pitrak", "Pıtrak motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Dikeniyle nazarı kovan ot",
      "Pıtrak, tarlada insanın üstüne yapışan dikenli bir ottur. Dikenlerinin kötü gözü uzaklaştırdığına inanıldı. "
      "Üstü dolu olduğu için bolluğu da anlatır: “pıtrak gibi” sözü çok meyve veren ağaç için söylenir.",
      "https://dergipark.org.tr/en/download/article-file/622385"),
    e("motif", "suyolu", "Su yolu motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Akıp giden hayat",
      "Kilimin kenarında kıvrılarak ilerler. Göçebe için su hayat demekti. Motif yenilenmeyi, arınmayı ve hiç durmadan "
      "akan yaşamı anlatır.",
      "https://dergipark.org.tr/en/download/article-file/622385"),
    e("motif", "sacbagi", "Saçbağı motifi", "Halı ve kilim", "Anadolu", "Dokuma motifi",
      "Söylenemeyen evlenme isteği",
      "Gelinin saçına takılan bağı gösterir. Genç kız evlenmek istediğini ailesine söyleyemez, kilimine saçbağı "
      "dokurdu. Büyükler kilime bakınca anlardı.",
      "https://en.wikipedia.org/wiki/Kilim_motifs"),

    e("cinimotif", "lale", "Lale motifi", "Çini, kumaş ve tezhip", "Osmanlı", "Çini motifi",
      "Bir çiçekte saklı ad",
      "Osmanlı sanatının baş çiçeği. Eski yazıda lale ile Allah kelimeleri aynı harflerle yazılır, bu yüzden Allah'ın "
      "birliğini anlatır.\n\nÇinide ince uzun, hançer gibi sivri yapraklı çizilir. Selimiye'deki ters lale de en ünlü örneklerinden.",
      "https://dergipark.org.tr/en/download/article-file/1614040"),
    e("cinimotif", "karanfil", "Karanfil motifi", "Çini ve kumaş", "Osmanlı", "Çini motifi",
      "Yelpaze gibi açan bahar",
      "Yandan bakılınca açılmış bir yelpazeye benzer. Baharı, yenilenmeyi ve güzelliği anlatır. 16. yüzyılda saray "
      "nakkaşı Kara Memi çiçekleri tanınacak kadar doğal çizmeye başlayınca çininin vazgeçilmezi oldu.",
      "https://acikbilim.yok.gov.tr/handle/20.500.12812/615199"),
    e("cinimotif", "hatayi", "Hatayi motifi", "Çini, tezhip ve kalem işi", "Osmanlı", "Çini motifi",
      "Hiçbir bahçede olmayan çiçek",
      "Gerçek bir çiçek değildir. Bir çiçeğin boyuna kesilmiş hâli hayalde süslenir, hangi çiçek olduğu artık "
      "anlaşılmaz. Kökeni Orta Asya'ya uzanır, adı da oradan gelir.",
      "https://dergipark.org.tr/en/download/article-file/1789704"),
    e("cinimotif", "rumi", "Rumi motifi", "Çini, taş ve ahşap", "Anadolu", "Selçuklu'dan beri",
      "Kanattan yaprağa dönüşen kıvrım",
      "Adı “Anadolu'ya ait” demek. Kıvrılan yarım yapraklara benzer, aslının kuş kanadı gibi hayvan biçimlerinden geldiği "
      "düşünülür. Selçuklu taş kapılarından Osmanlı çinilerine kadar her yerde görürsün.",
      "https://acikerisim.anadolu.edu.tr/bitstreams/18cd2a02-f827-4bb5-a67f-d41890afc023/download"),
    e("cinimotif", "cintemani", "Çintemani motifi", "Çini, halı ve kaftan", "Osmanlı", "Çini motifi",
      "Üç benek, iki dalga: gücün işareti",
      "Üç yuvarlak ve dalgalı iki çizgiden oluşur. Benekleri parsın, çizgileri kaplanın postuna benzetilir. Kuvvet, "
      "kudret ve saltanat anlattığı için padişah kaftanlarına dokundu, çinilere ve Uşak halılarına da işlendi.",
      "https://artsandculture.google.com/story/0AXRPF7xZCaWnQ"),
    e("cinimotif", "saz", "Saz yaprağı motifi", "Topkapı Sarayı çinileri", "Osmanlı", "16. yüzyıl",
      "Hançer gibi kıvrılan yaprak",
      "Uzun, sivri ve tırtıklı bir yaprak. Bu üsluba “saz yolu” denir ve ilk büyük ustası saray nakkaşı Şah Kulu'dur. "
      "Yaprakların arasında bazen ejderha, bazen efsanevi kuşlar gizlenir.",
      "https://core.ac.uk/download/395351327.pdf"),
    e("cinimotif", "kartal", "Çift başlı kartal", "Kubadabad çinileri", "Konya", "Selçuklu, 13. yüzyıl",
      "İki yöne birden bakan koruyucu",
      "Selçuklu saray çinilerinin en ünlü figürü. Sultanın gücünü ve koruyuculuğu anlattığı düşünülür, bazılarının "
      "göğsünde yazı bulunur. Osmanlı süslemesinde ise neredeyse hiç görülmez.",
      "https://acikbilim.yok.gov.tr/handle/20.500.12812/446083"),
    e("cinimotif", "yildiz", "Sekiz köşeli yıldız", "Selçuklu çinileri", "Anadolu", "Selçuklu, 13. yüzyıl",
      "Birbirini tamamlayan yıldız ve haç",
      "Selçuklu ustaları yıldız biçimli çinileri, aralarına giren haç biçimli çinilerle birleştirip duvarı boşluksuz "
      "kapladı. Selçuklu yapılarını ilk bakışta tanıtan desen budur.",
      "https://dergipark.org.tr/tr/pub/kdeniz/article/1021759"),
    e("cinimotif", "boga", "Boğa başı motifi", "Hacılar çanakları", "Burdur", "MÖ 6. binyıl dolayları",
      "Çömleğe çizilen güç",
      "Anadolu'nun ilk boyalı çömleklerinde geniş boynuzlu boğa başları görülür. Boğa eski Anadolu'da gücün ve "
      "bereketin simgesiydi, Hititlerde fırtına tanrısının kutsal hayvanı oldu.",
      "https://artsandculture.google.com/story/gQUBKKKj6nJw3g"),
]

# Wikimedia Commons'ta elle seçilmiş fotoğraflar. Burada olmayan eserin fotoğrafı Vikipedi sayfasından alınır.
FOTOGRAFLAR = {
    "kades": "Treaty of Kadesh.jpg",
    "cingene": "The Gypsy Girl Mosaic of Zeugma with bg.jpg",
    "karun": "Uşak Winged Karun Treasure fake seahorse brooch 2303.jpg",
    "kurs": "Sundisk Alacahoyuk.jpg",
    "herakles": "Antalya Museum - Weary Hercules.jpg",
    "sfenks": "Museum Boğazkale Sphinx 05.jpg",
    "truva": "Troy Museum Troad Gold (Ankara picture) Basket earring 2400 BC 3490.jpg",
    "edebali": "Bilecik - Şeyh Edebali türbesi.jpg",
    "zeynelbey": "Zeynel Bey Mausoleum, Hasankeyf.jpg",
    "kubadabad": "Konya Karatay Ceramics Museum Kubad Abad Palace tile 2389.jpg",
    "kutahya": "Ewer. Kutahya, glazed. 1st half of the 18th century CE. Museum of Islamic Art (Tiled Kiosk), Istanbul, Turkey.jpg",
    "avanos": "Avanos-Poterie (1).jpg",
    "inandik": "The İnandık vase, a Hittite four-handled large terracota vase with scenes in relief depicting a sacred "
               "wedding ceremony, mid 17th century, found in İnandıktepe, Museum of Anatolian Civilizations, Ankara (26167755270).jpg",
    "konyahali": "Seljuq Rug from the Alaaddin Mosque in Konya (TIEM 681).jpg",
    "usak": "Anatolia, ushak, tappeto di tipo ushak a stelle, xvii secolo.jpg",
    "hereke": "Silk Hereke rug. Over 1200 knots per square inch.jpg",
}
