"""Kütüphanenin hazır koleksiyonu. Her eser: ad, yer, şehir, dönem, tek cümle, hikâye, kaynak, Vikipedi sayfası."""

RAFLAR = {
    "muze": ("Müzelerdeki eserler", "Bugün vitrinde duran, yolculuğu bilinen eserler"),
    "yapi": ("Ayaktaki yapılar", "Yüzyıllardır yerinde duran taşlar"),
    "deprem": ("6 Şubat'ın izleri", "Depremde yıkılan ya da ağır hasar alan, sonra ayağa kaldırılan yapılar"),
    "motif": ("Motiflerin dili", "Kilime dokunan anlamlar"),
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
      "2012'de Almanya'da bulundu, 2013'te Türkiye'ye döndü.",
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

    e("deprem", "habib", "Habib-i Neccar Camii", "Antakya", "Hatay", "6 Şubat 2023'te yıkıldı",
      "1055 gün sonra yeniden açıldı",
      "Anadolu'nun ilk camisi olarak kabul edilir, adını Habib-i Neccar'dan alır. 6 Şubat depreminde yıkıldı. 28 "
      "yıllık imamı o günü “Evimi değil, camimi merak ettim” diye anlatıyor. Aslına uygun yeniden yapıldı ve 27 "
      "Aralık 2025'te açıldı.",
      "https://www.trthaber.com/haber/turkiye/murat-kurum-habib-i-neccar-camii-antakyanin-kalbi-933161.html",
      "Habib-i Nejjar Mosque"),
    e("deprem", "antepkale", "Gaziantep Kalesi", "Şahinbey", "Gaziantep", "6 Şubat 2023'te ağır hasar aldı",
      "Düşen taşları tek tek numaralandı",
      "Depremde burçları ve duvarları yamaçtan aşağı döküldü. Uzmanlar düşen tarihî taşları toplayıp numaralandırdı, "
      "temeli güçlendirdi. Yaklaşık iki buçuk yıl süren onarım tamamlandı.",
      "https://www.arkeolojikhaber.com/haber-gaziantep-kalesi-restorasyonu-tamamlandi-43040/", "Gaziantep Castle"),
    e("deprem", "malatya", "Malatya Yeni Cami", "Battalgazi", "Malatya", "6 Şubat 2023'te yıkıldı",
      "Şehrin simgesi Aralık 2026'da geri döndü",
      "Asıl adı Hacı Yusuf Taş Camii, ama Malatyalılar ona Yeni Cami der. 6 Şubat depremlerinde yıkıldı. Aslına uygun "
      "yeniden yapıldı ve 15 Aralık 2026'da ibadete açıldı.",
      "https://www.mihraphaber.com/haber/29344684/malatyada-yeni-camii-depremin-ardindan-yeniden-ibadete-acildi"),

    e("motif", "elibelinde", "Elibelinde motifi", "Anadolu kilimleri", "Anadolu", "Geleneksel motif",
      "Annelik ve bereket",
      "Ellerini beline koymuş bir kadını gösterir. Anneliği, doğurganlığı ve bereketi anlatır. Dokuyan kadınlar "
      "söyleyemediklerini ilmekle yazmış."),
    e("motif", "goz", "Göz motifi", "Anadolu kilimleri", "Anadolu", "Geleneksel motif",
      "Nazara karşı dokunan bakış",
      "Kötü bakışın ancak başka bir gözle durdurulabileceğine inanılırdı. Bu yüzden kilime göz dokunur, evi ve "
      "sahibini nazardan koruduğu düşünülürdü."),
]
