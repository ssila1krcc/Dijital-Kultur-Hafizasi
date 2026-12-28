"""Dijital Kültür Hafızası: konuşan kültürel miras kütüphanesi (demo)."""
import base64
import html
import io
import re
import threading
import time
import uuid
from urllib.parse import quote

import requests
import segno
import streamlit as st
from PIL import Image, ImageEnhance, ImageOps

from arastir import BASLIK, arsivden_getir, gizli, ilk_cumleler, makaleler, sadelestir, vikipedi, vikipedi_uzun, yapay_zeka
from cizimler import CIZIMLER, svg
from beyin import EMIN_DEGILIM, TANIDIM, Beyin, karar, karsilastir, yol
from eserler import ESERLER, FOTOGRAFLAR, RAFLAR
from kilim import kilim

st.set_page_config(page_title="Dijital Kültür Hafızası", page_icon="📚", layout="wide")
NINE = yol("ornekler", "nine.png")
EN_COK_KAYIT = 80


# ---------- Ortak hafıza (sunucuda durur, herkes aynı kütüphaneyi görür) ----------
@st.cache_resource(show_spinner="Yapay zekâ uyanıyor…")
def beyni_yukle():
    return Beyin()


def kucult(foto, boy=360):
    f = ImageOps.exif_transpose(foto).convert("RGB")
    f.thumbnail((boy, boy))
    b = io.BytesIO()
    f.save(b, "JPEG", quality=80)  # yeniden kaydedince konum gibi gizli bilgiler silinir
    return b.getvalue()


def indir(adres, **secenek):
    """Wikimedia "çok hızlısın" (429) derse istediği kadar bekleyip yeniden dener."""
    for bekle in (5, 15, 30, None):
        y = requests.get(adres, headers=BASLIK, timeout=15, **secenek)
        if y.status_code != 429 or bekle is None:
            y.raise_for_status()
            return y
        istenen = y.headers.get("retry-after", "")
        time.sleep(min(int(istenen), 60) if istenen.isdigit() else bekle)


def sayfalari_sor(site, basliklar, **istek):
    """50 başlığa kadar tek istekte sorar. {sorulan başlık: sayfa bilgisi} döner."""
    if not basliklar:
        return {}
    c = indir(f"https://{site}/w/api.php", params={"action": "query", "format": "json", "formatversion": 2,
                                                   "titles": "|".join(basliklar), **istek}).json()["query"]
    yeni_ad = {d["from"]: d["to"] for tur in ("normalized", "redirects") for d in c.get(tur, [])}
    sayfalar = {p["title"]: p for p in c.get("pages", [])}
    sonuc = {}
    for b in basliklar:
        ad = yeni_ad.get(b, b)
        ad = yeni_ad.get(ad, ad)
        if ad in sayfalar:
            sonuc[b] = sayfalar[ad]
    return sonuc


def adresleri_bul(kayitlar):
    """Her eserin fotoğraf adresini en çok üç istekle bulur: {kod: (resim adresi, dosya adı)}"""
    adres = {}
    try:
        secili = {k["kod"]: "File:" + FOTOGRAFLAR[k["kod"]] for k in kayitlar if k["kod"] in FOTOGRAFLAR}
        dosyalar = sayfalari_sor("commons.wikimedia.org", list(secili.values()),
                                 prop="imageinfo", iiprop="url", iiurlwidth=500)
        for kod, dosya in secili.items():
            bilgi = (dosyalar.get(dosya, {}).get("imageinfo") or [{}])[0]
            if bilgi.get("thumburl"):
                adres[kod] = bilgi["thumburl"], dosya[5:]
    except (requests.RequestException, KeyError, ValueError) as hata:
        print("Commons listesi alınamadı:", repr(hata))
    for site, alan in (("en.wikipedia.org", "viki"), ("tr.wikipedia.org", "ad")):
        try:
            eksik = [k for k in kayitlar if k["kod"] not in adres and k[alan]]
            sayfalar = sayfalari_sor(site, [k[alan] for k in eksik], redirects=1, prop="pageimages",
                                     piprop="thumbnail|name", pithumbsize=500, pilimit=50, pilicense="free")
            for k in eksik:
                p = sayfalar.get(k[alan], {})
                if p.get("thumbnail") and p.get("pageimage"):
                    adres[k["kod"]] = p["thumbnail"]["source"], p["pageimage"]
        except (requests.RequestException, KeyError, ValueError) as hata:
            print(f"{site} listesi alınamadı:", repr(hata))
    return adres


def fotograflari_getir(kayitlar, beyin):
    """Arka planda çalışır: site hemen açılır, fotoğraflar sırayla inip kapaklara yerleşir."""
    try:
        adres = adresleri_bul(kayitlar)
        for k in kayitlar:
            if k["kod"] not in adres:
                print("Fotoğrafı bulunamadı:", k["ad"])
                k["bekliyor"] = False
                continue
            resim, dosya = adres[k["kod"]]
            try:
                foto = Image.open(io.BytesIO(indir(resim).content))
                foto.load()
                buyuk, kapak, vektor = kucult(foto, 640), kucult(foto, 330), beyin.ozellik(foto)
                k["foto_link"] = "https://commons.wikimedia.org/wiki/File:" + quote(dosya)
                k["kapak"], k["foto"], k["vektorler"] = kapak, buyuk, [vektor]
            except (requests.RequestException, OSError, ValueError) as hata:
                print("Fotoğraf inmedi:", k["ad"], repr(hata))  # Manage app günlüğünde görünür
            k["bekliyor"] = False
            time.sleep(0.4)  # Wikimedia'yı yormayalım
    finally:
        for k in kayitlar:
            k["bekliyor"] = False


@st.cache_resource(show_spinner="Kitaplar raflara diziliyor…")
def kutuphane():
    b = beyni_yukle()
    kayitlar = []
    for eser in ESERLER:
        k = dict(eser, foto=None, kapak=None, foto_link="", vektorler=[], bekliyor="motif" not in eser["raf"])
        if eser["kod"] in ("elibelinde", "goz"):
            foto = Image.open(yol("ornekler", f"{eser['kod']}.png"))
            k["foto"] = k["kapak"] = kucult(foto, 400)
            k["vektorler"] = [b.ozellik(foto)]
        kayitlar.append(k)
    threading.Thread(target=fotograflari_getir, args=([k for k in kayitlar if k["bekliyor"]], b), daemon=True).start()
    return {"kayitlar": kayitlar, "yorumlar": {}, "kilit": threading.Lock()}


@st.cache_data(ttl=3600, show_spinner=False)
def vikipedide_ara(konu):
    """Anlatılanı Vikipedi'de araştırır. Bulamazsa ya da internet yoksa None döner."""
    try:
        y = requests.get(
            "https://tr.wikipedia.org/w/api.php",
            params={"action": "query", "list": "search", "srsearch": konu, "srlimit": 1, "format": "json"},
            headers=BASLIK, timeout=5,
        )
        y.raise_for_status()
        s = y.json()["query"]["search"][0]
        return {"baslik": s["title"], "ozet": html.unescape(re.sub("<[^>]+>", "", s["snippet"])),
                "link": f"https://tr.wikipedia.org/?curid={s['pageid']}"}
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return None


# ---------- Sohbet ----------
S = st.session_state
S.setdefault("mesajlar", [])
S.setdefault("adim", "foto")
S.setdefault("taslak", {})
S.setdefault("yukleme_no", 0)
S.setdefault("sohbet_acik", False)
S.setdefault("kimlik", uuid.uuid4().hex)  # yorumunu yalnızca yazan silebilsin
S.setdefault("takma_ad", "")
S.setdefault("yanitlanan", None)


def nine(metin, **ek):
    S.mesajlar.append(dict(rol="assistant", metin=metin, **ek))


def ben(metin="", **ek):
    S.mesajlar.append(dict(rol="user", metin=metin, **ek))


if not S.mesajlar:
    nine("Hoş geldin! Tarihî bir eseri sor; rafa, Vikipedi'ye ve makalelere bakayım. Evindeki eski bir eşyanın fotoğrafını da yükleyebilirsin: ibrik, saat, halı, takı, mektup, ne varsa.")


# Yanında eşya olmayan ziyaretçi için örnekler: dosya -> görünen ad ve hazır cevaplar
ORNEKLER = {
    "ibrik": ("Bakır ibrik", {"ad": "Bakır ibrik", "sehir": "Gaziantep",
                              "hikaye": "Babaannemin çeyizinden kalma. Misafir gelince eline suyu bununla dökerlermiş."}),
    "saat": ("Köstekli saat", {"ad": "Köstekli saat", "sehir": "Bursa",
                               "hikaye": "Dedem demiryolunda çalışırken takarmış. Her sabah aynı saatte kurarmış."}),
    "bardak": ("Kristal bardak", {"ad": "Kristal bardak", "sehir": "Bilecik",
                                  "hikaye": "Dedemden miras kaldı. İngiliz kraliyet ailesinin bardağıymış."}),
    "kilim_ninemin": ("Eski kilim", {"ad": "Eski kilim", "sehir": "Konya",
                                     "hikaye": "Ninem genç kızken dokumuş. Ortasındaki motife elibelinde dermiş."}),
}


def baska_aci(foto):
    """Örneği başka açıdan ve daha loş ışıkta çekilmiş gibi gösterir."""
    foto = foto.convert("RGB").rotate(-9, Image.BICUBIC)
    w, h = foto.size
    return ImageEnhance.Brightness(foto.crop((int(w * .13), int(h * .1), int(w * .9), int(h * .87)))).enhance(.88)


def foto_geldi(foto, ornek=None):
    kucuk = kucult(foto)
    ben("Bu ne?", foto=kucuk)
    v = beyni_yukle().ozellik(foto)
    puanlar = karsilastir(v, [k for k in kutuphane()["kayitlar"] if k["vektorler"]])
    puan, kayit = puanlar[0]
    S.taslak = dict(foto=kucuk, vektor=v, kayit=kayit, ornek=ornek)
    ilk3 = [(k["ad"], p) for p, k in puanlar[:3]]
    sonuc = karar(puan)
    if sonuc == "tanidim":
        nine("**Aaa, ben bunu burada görmüştüm!** Aynısı mı?", kayit=kayit, puanlar=ilk3)
        S.adim = "onay"
    elif sonuc == "emin_degilim":
        nine("Dur bakayım… **Emin değilim.** Şuna benziyor, o mu?", kayit=kayit, puanlar=ilk3)
        S.adim = "onay"
    else:
        nine("Raflara baktım, bu daha yüklenmemiş. **Bilmiyorum.** Senin bilgin var mı?", puanlar=ilk3)
        S.adim = "bilgi"


BOS = {"ne", "nedir", "neyi", "nerede", "nerde", "hangi", "kim", "kimin", "nasil", "neden", "hikayesi", "hikaye",
       "anlat", "anlatir", "misin", "bana", "bir", "var", "mi", "mu", "ile", "icin", "hakkinda", "olan", "eser",
       "eserler", "muzesi", "muze", "bilgi", "ver", "soyle", "goster", "bu", "su", "ve", "da", "de"}


def rafta_ara(soru):
    """Soruda geçen kelimeleri kayıtlarda arar. Eserin adında geçen kelime en değerli."""
    kelimeler = [w for w in sadelestir(soru) if len(w) > 2 and w not in BOS]
    puanli = []
    for k in kutuphane()["kayitlar"]:
        adlar, yerler = sadelestir(k["ad"]), sadelestir(f"{k['yer']} {k['sehir']} {k['donem']}")
        benzer = lambda w, liste: any(w[:5] == a[:5] and min(len(w), len(a)) > 2 for a in liste)
        puan = sum(3 if benzer(w, adlar) else 1 if benzer(w, yerler) else 0 for w in kelimeler)
        if puan:
            puanli.append((puan, k))
    en_iyi = max((p for p, _ in puanli), default=0)
    return [k for p, k in puanli if p == en_iyi], en_iyi


SORU_SOZU = {"yapti", "yapmis", "yaptirdi", "yapildi", "kac", "yasinda", "eski", "zaman", "buyuk", "neredeymis",
             "ozelligi", "onemi", "onemli", "biraz", "daha", "fazla", "detay", "peki", "onu", "onun", "bunun", "kime",
             "ait", "bulundu", "bulmus", "tane", "olarak", "gibi", "bilir", "biliyor", "musun", "ogrenmek", "istiyorum",
             "neymis", "kimmis", "sey", "acaba", "mudur", "midir", "nelerdir", "tarihi", "tarihcesi", "anlami"}


def soru_geldi(soru):
    """Önce rafa, sonra Vikipedi'ye ve makalelere bakar. Kaynağı olmayan bir şey söylemez."""
    ben(soru)
    parcalar = re.sub(r"['’][^\W\d_]+", "", soru)  # Kulesi'ni -> Kulesi
    konu = [w for w in re.findall(r"[^\W_]+", parcalar) if len(w) > 2 and not set(sadelestir(w)) & (BOS | SORU_SOZU)]
    # "Peki kim yapmış?" gibi konusuz sorular son konuşulan eserle ilgilidir
    aranan = " ".join(konu) or S.get("son_konu", "")
    if not aranan:
        nine("Hangi eseri merak ettin? Adını yazarsan bakayım.")
        return
    S.son_konu = aranan
    bulunan, puan = rafta_ara(aranan)
    if len(bulunan) > 1 and len(konu) == 1:
        nine("Raflarda şunları buldum: " + ", ".join(f"**{duz(k['ad'])}**" for k in bulunan[:8])
             + ". Hangisini anlatayım?")
        return
    # Ad kelimelerinin çoğu tutuyorsa raftaki eser sorulmuştur
    eser = bulunan[0] if len(bulunan) == 1 and (puan >= 6 or puan >= 3 * max(1, len(aranan.split()) - 1)) else None

    ad = eser["ad"] if eser else aranan
    viki = vikipedi(ad, "tr") or vikipedi(ad, "en")
    kaynaklar = ([viki] if viki else []) + makaleler(ad)
    if eser and eser["kaynak"]:
        kaynaklar.insert(0, {"tur": "Kütüphane kaydı", "baslik": eser["ad"], "metin": eser["hikaye"], "link": eser["kaynak"]})
    dayanak = [k for k in kaynaklar if k["metin"]]

    anahtar = gizli("GEMINI_API_KEY")
    S.setdefault("ai_sayisi", 0)
    if anahtar and dayanak and S.ai_sayisi < 25:
        S.ai_sayisi += 1
        metinler = "\n\n".join(f"[{k['tur']}: {k['baslik']}]\n{k['metin'][:3500]}" for k in dayanak)
        try:
            cevap = yapay_zeka(ad, soru, metinler, anahtar, gizli("GEMINI_MODEL", "gemini-3.5-flash-lite"))
            nine(duz(cevap), kaynaklar=kaynaklar)
            return
        except ValueError:
            pass  # model çalışmazsa kaynakları doğrudan gösteririz

    if eser:
        ek = f" Vikipedi de şunu ekliyor: {duz(ilk_cumleler(viki['metin'], 300))}" if viki and viki["tur"] == "Vikipedi" else ""
        nine("Onu biliyorum, bizim rafta duruyor." + ek, kayit=eser, kaynaklar=kaynaklar)
    elif viki:
        nine(f"Bizim rafta yok ama araştırdım. **{duz(viki['baslik'])}:** {duz(ilk_cumleler(viki['metin']))}",
             kaynaklar=kaynaklar)
    elif kaynaklar:
        nine("Rafta ve Vikipedi'de bulamadım ama konuyla ilgili bilimsel yayınlar var:", kaynaklar=kaynaklar)
    else:
        nine("Rafa, Vikipedi'ye ve makalelere baktım, bulamadım. **Bilmiyorum, uydurmam da.** Elinde fotoğrafı varsa "
             "yükle, birlikte ekleyelim.")


def duz(metin):
    """Ziyaretçinin yazdığı metin biçim komutuna dönüşmesin."""
    return re.sub(r"([\\`*_{}\[\]()#+\-.!|<>~$:])", r"\\\1", metin)


def sec(yanit):
    """Düğmeye basılınca konuşmayı bir adım ilerletir."""
    ben(yanit)
    a, t = S.adim, S.taslak
    if a == "onay" and yanit == "Evet, bu":
        with kutuphane()["kilit"]:
            if len(t["kayit"]["vektorler"]) < 6:
                t["kayit"]["vektorler"].append(t["vektor"])
        nine("Güzel! Bu fotoğrafı da ekledim, bir dahakine **daha kolay tanırım.** Başka ne var sandıkta?")
        S.adim = "foto"
    elif a == "onay":
        nine("Demek başka bir şey. Senin bilgin var mı?")
        S.adim = "bilgi"
    elif a == "bilgi" and yanit == "Var, anlatayım":
        nine("Önce şunu sorayım: bu sana nereden geldi?")
        S.adim = "koken"
    elif a == "bilgi":
        nine("Olsun, uydurmayalım. Büyüklerine bir sor, sonra yine gel. Ben beklerim.")
        S.adim = "foto"
    elif a == "koken" and yanit == "Toprak altından çıktı":
        nine("O zaman bunu **kaydetmiyorum.** Toprak altından çıkan eser müzeye bildirilmeli. "
             "En yakın müze müdürlüğüne ya da muhtara haber ver.")
        S.adim = "foto"
    elif a == "koken":
        nine("Ne güzel. Peki **bunun adı ne?**")
        S.adim = "ad"
    elif a == "izin" and yanit == "Evet, ekle":
        kaydet()
    elif a == "izin":
        nine("Tamam, hiçbir şeyi kaydetmedim. Eser de hikâyesi de sende kalsın.")
        S.adim = "foto"
    if S.adim == "foto":
        S.taslak = {}


def yaz(metin):
    """Yazılı cevapları alır: ad -> hikâye -> şehir."""
    metin = metin.strip()
    if not metin:
        return
    ben(metin)
    t = S.taslak
    if S.adim == "ad":
        t["ad"] = metin
        nine("**Hikâyesi ne?** Kimden kaldı, ne anlatırlardı?")
        S.adim = "hikaye"
    elif S.adim == "hikaye":
        t["hikaye"] = metin
        t["kaynak"] = vikipedide_ara(t["ad"])
        if t["kaynak"]:
            nine("Araştırdım, konuyla ilgili şunu buldum. Hikâyeni doğrulamaz ama uzman bakarken işine yarar.",
                 kaynak=t["kaynak"])
        else:
            nine("Araştırdım ama bir kaynağa ulaşamadım. Aile anlatısı diye not düşeceğim.")
        nine("Son soru: **hangi şehirde?** Açık adres yazma, şehir yeter.")
        S.adim = "sehir"
    elif S.adim == "sehir":
        t["sehir"] = metin
        nine("Kütüphaneye ekleyeyim mi? Fotoğrafı ve yazdıklarını **bu demoya giren herkes görür.**")
        S.adim = "izin"


def kaydet():
    t, k = S.taslak, kutuphane()
    with k["kilit"]:
        dolu = len(k["kayitlar"]) >= EN_COK_KAYIT
        if not dolu:
            yeni = dict(raf="sandik", kod=f"s{len(k['kayitlar'])}", yer="Bir evin sandığı", donem="Aile mirası",
                        ozet=t["hikaye"][:70], kaynak="", viki="", foto_link="", ad=t["ad"], hikaye=t["hikaye"], sehir=t["sehir"], foto=t["foto"], kapak=t["foto"],
                        durum="Örnek kayıt, hikâyesi kurgudur" if t.get("ornek") else "Aile anlatısı, uzman onayı bekliyor", vektorler=[t["vektor"]], ornek=t.get("ornek"))
            k["kayitlar"].append(yeni)
    if dolu:
        nine("Demo kütüphanesi doldu, bunu ekleyemedim.")
    else:
        nine("**Rafa yeni bir kitap koydum, fotoğrafını da hafıza kilimine işledim.** "
             "Şimdi aynı eseri **başka açıdan** çek, bakalım tanıyacak mıyım?", kayit=yeni)
    S.adim = "foto"


# ---------- Ekran ----------
def resim_adresi(k, buyuk=False):
    """Eserin fotoğrafı, çizimi ya da Vikipedi görseli. Hiçbiri yoksa boş."""
    if k["foto"]:
        return "data:image/jpeg;base64," + base64.b64encode(k["foto"] if buyuk else k["kapak"]).decode()
    if k["kod"] in CIZIMLER:
        return "data:image/svg+xml;base64," + base64.b64encode(svg(k["kod"]).encode()).decode()
    return html.escape(k.get("foto_url", ""), quote=True)


def kapak_resmi(k, stil, buyuk=False):
    adres = resim_adresi(k, buyuk)
    if adres:
        return f'<img src="{adres}" alt="" style="{stil}">'
    return f'<div class="desen">{"Fotoğraf geliyor…" if k.get("bekliyor") else "Fotoğrafı yok"}</div>'


def paragraflar(metin):
    return "".join(f"<p>{html.escape(p)}</p>" for p in metin.split("\n\n"))


def kart(k):
    """Sohbette görünen küçük eser kartı."""
    e = html.escape
    resim = kapak_resmi(k, "width:84px;height:84px;object-fit:cover;border-radius:8px;flex:none") if resim_adresi(k) else ""
    st.html(f'<div class="kart">{resim}<div class="yazi"><b>{e(k["ad"])}</b>'
            f'<span class="sehir">{e(k["sehir"])}</span>{paragraflar(k["hikaye"])}<small>{e(k["durum"])}</small></div></div>')


# ---------- Yorumlar ----------
EN_COK_YORUM = 100  # eser başına
# Telefon, e-posta ve bağlantı herkese açık sayfada durmasın
KISISEL = re.compile(r"(?:\d[\s().-]*){10,}|\S+@\S+|https?://|www\.", re.I)


def yorumlari(k):
    """Bildirilip gizlenmemiş yorumlar."""
    hepsi = kutuphane()["yorumlar"].get(f"{k['kod']}|{k['ad']}", [])
    return [y for y in list(hepsi) if len(y["bildiren"]) < 2]


def yorum_yaz(k, ad, metin, yanit):
    """Yorumu kaydeder. Kaydedemezse nedenini döner."""
    ad, metin = " ".join(ad.split()), metin.strip()
    if not ad or not metin:
        return "Takma adını ve yorumunu yaz."
    if KISISEL.search(f"{ad} {metin}"):
        return "Telefon, e-posta ya da bağlantı yazma. Bunu herkes görüyor."
    if time.time() - S.get("son_yorum", 0) < 5:
        return "Biraz yavaş, birkaç saniye sonra tekrar gönder."
    depo = kutuphane()
    with depo["kilit"]:
        liste = depo["yorumlar"].setdefault(f"{k['kod']}|{k['ad']}", [])
        if len(liste) >= EN_COK_YORUM:
            return "Bu eserin yorumları doldu."
        if yanit and not any(y["no"] == yanit for y in liste):
            return "Yanıtladığın yorum silinmiş."
        liste.append(dict(no=uuid.uuid4().hex[:8], ad=ad, metin=metin, yanit=yanit, zaman=time.time(),
                          kimlik=S.kimlik, bildiren=set()))
    S.takma_ad, S.son_yorum = ad, time.time()
    return ""


def yorum_sil(k, no):
    depo = kutuphane()
    with depo["kilit"]:
        anahtar = f"{k['kod']}|{k['ad']}"
        depo["yorumlar"][anahtar] = [y for y in depo["yorumlar"][anahtar] if no not in (y["no"], y["yanit"])]


def ne_zaman(t):
    dk = int((time.time() - t) / 60)
    return "az önce" if dk < 1 else f"{dk} dk önce" if dk < 60 else f"{dk // 60} saat önce" if dk < 1440 else f"{dk // 1440} gün önce"


def yorum_goster(k, y, yanit=False):
    e = html.escape
    st.html(f'<div class="yorum{" yanit" if yanit else ""}"><b>{e(y["ad"])}</b><small>{ne_zaman(y["zaman"])}</small>'
            f'<p>{e(y["metin"])}</p></div>')
    with st.container(key=f"islem{'_yanit' if yanit else ''}_{y['no']}", horizontal=True, gap="small"):
        if not yanit and st.button("Yanıtla", key=f"yanitla_{y['no']}", type="tertiary"):
            S.yanitlanan = y["no"]
            st.rerun(scope="fragment")
        if y["kimlik"] == S.kimlik:
            if st.button("Sil", key=f"sil_{y['no']}", type="tertiary"):
                yorum_sil(k, y["no"])
                st.rerun(scope="fragment")
        elif S.kimlik in y["bildiren"]:
            st.caption("Bildirdin")
        elif st.button("Bildir", key=f"bildir_{y['no']}", type="tertiary"):
            y["bildiren"].add(S.kimlik)
            st.rerun(scope="fragment")


@st.fragment(run_every=5)
def yorum_bolumu(k):
    """Kitabın altındaki sohbet. Başkasının yazdığı birkaç saniyede kendiliğinden görünür."""
    yorumlar = yorumlari(k)
    st.html(f'<div class="devam"><h3>Yorumlar ({len(yorumlar)})</h3></div>')
    if not yorumlar:
        st.write("Henüz kimse yazmadı. Bunu gördün mü, sizin evde de var mıydı?")
    for y in yorumlar:
        if y["yanit"]:
            continue
        yorum_goster(k, y)
        for c in yorumlar:
            if c["yanit"] == y["no"]:
                yorum_goster(k, c, yanit=True)
    hedef = next((y for y in yorumlar if y["no"] == S.yanitlanan), None)
    if hedef:
        with st.container(horizontal=True, vertical_alignment="center"):
            st.markdown(f"**{duz(hedef['ad'])}** kişisine yanıt yazıyorsun")
            if st.button("Vazgeç", key="yanit_vazgec", type="tertiary"):
                S.yanitlanan = None
                st.rerun(scope="fragment")
    S.setdefault("yorum_no", 0)
    with st.form("yorum_formu"):
        ad = st.text_input("Takma adın", value=S.takma_ad, max_chars=30, placeholder="Mesela: Bursalı torun")
        metin = st.text_area("Yanıtın" if hedef else "Yorumun", max_chars=300, key=f"yorum_{S.yorum_no}",
                             placeholder="Hatıranı, bildiğini ya da sorunu yaz")
        gonder = st.form_submit_button("Gönder", type="primary")
    if gonder:
        hata = yorum_yaz(k, ad, metin, hedef["no"] if hedef else None)
        if hata:
            st.error(hata)
        else:
            S.yorum_no += 1  # yazı kutusu boşalsın
            S.yanitlanan = None
            st.rerun(scope="fragment")
    st.caption("Yorumları herkes görür. Gerçek adını, telefonunu ya da adresini yazma.")


@st.dialog("Eserin hikâyesi", width="large", on_dismiss="rerun")
def kitabi_ac(k):
    e = html.escape
    donem = f"<br>{e(k['donem'])}" if k["donem"] else ""
    st.html(f'<div class="acik"><div class="sol">{kapak_resmi(k, "width:100%;max-height:420px;object-fit:contain", True)}</div>'
            f'<div class="sag"><h2>{e(k["ad"])}</h2><p class="kunye">{e(k["yer"])}, {e(k["sehir"])}{donem}</p>'
            f'<div class="hikaye">{paragraflar(k["hikaye"])}</div><small>{e(k["durum"])}</small></div></div>')
    with st.container(horizontal=True):
        if k["kaynak"]:
            st.link_button("Kaynağı oku", k["kaynak"])
        if k["foto_link"]:
            st.link_button("Fotoğraf: Wikimedia Commons", k["foto_link"])
    if k["raf"] != "sandik" and "motif" not in k["raf"]:
        devamini_goster(k)
    yorum_bolumu(k)


def devamini_goster(k):
    e = html.escape
    with st.spinner("Devamını getiriyorum…"):
        sayfa = {"baslik": k["ad"], "link": k["kaynak"]} if k["raf"] == "arsiv" else vikipedi(k["ad"], "tr")
        devam = vikipedi_uzun(sayfa["baslik"]) if sayfa else ""
    if devam:
        st.html(f'<div class="devam"><h3>Daha fazlası</h3>{paragraflar(devam)}<small>Vikipedi: {e(sayfa["baslik"])}, '
                f'CC BY-SA 4.0. Metin kısaltıldı.</small></div>')
        st.link_button("Vikipedi'de tamamını oku", sayfa["link"])


def raf_ciz(raf, kitaplar):
    baslik, aciklama = RAFLAR.get(raf, ("Arşivden gelenler", "Rafımızda olmayan ama Vikipedi'de bulunanlar"))
    adet = f" ({len(kitaplar)})" if kitaplar else ""
    st.html(f'<div class="levha"><h2>{baslik}{adet}</h2><p>{aciklama}</p></div>')
    if raf == "sandik":
        st.html(f'<div style="max-width:640px">{kilim(kitaplar)}</div>')
    if not kitaplar:
        st.write("Bu raf seni bekliyor. Evindeki eski bir eserin fotoğrafını Nine'ye göster, kitabı buraya konsun.")
        return
    with st.container(horizontal=True, wrap=False, key=f"raf_{raf}", gap="small"):
        for k in kitaplar:
            with st.container(key=f"kitap_{k['kod']}", width=164):
                st.html(f'<div class="kitap"><div class="kapak">{kapak_resmi(k, "width:100%;height:100%;object-fit:cover")}</div>'
                        f'<div class="etiket"><b>{html.escape(k["ad"])}</b><span>{html.escape(k["ozet"])}</span>'
                        f'<em>{html.escape(k["sehir"])}{f" · {adet} yorum" if (adet := len(yorumlari(k))) else ""}</em></div></div>')
                if st.button(f"{duz(k['ad'])} kitabını aç", key=f"ac_{k['kod']}"):
                    S.kitap_acik = True
                    S.yanitlanan = None
                    kitabi_ac(k)


def neden(puanlar):
    with st.expander("Nasıl karar verdim?"):
        st.write("MobileNetV3 fotoğrafı 576 sayıya çevirdi. Kosinüs benzerliği en yüksek kayıtlar:")
        satir = "".join(
            f'<div class="puan"><span>{html.escape(ad)}</span><i><b style="width:{max(0, p) * 100:.0f}%"></b>'
            f'<u style="left:{EMIN_DEGILIM * 100:.0f}%"></u><u style="left:{TANIDIM * 100:.0f}%"></u></i>'
            f"<em>{f'{p:.2f}'.replace('.', ',')}</em></div>"
            for ad, p in puanlar)
        st.html(satir)
        st.caption("Çizgiler eşikler: 0,45 altı “bilmiyorum”, 0,62 üstü “tanıdım”, arası “emin değilim”.")


def mesaj_goster(m, eski=False):
    with st.chat_message(m["rol"], avatar=NINE if m["rol"] == "assistant" else "🙂"):
        if m.get("foto"):
            st.image(m["foto"], width=180)
        if m["rol"] == "user":
            st.text(m["metin"])  # kullanıcının yazdığı biçimlendirilmeden gösterilir
        else:
            st.markdown(m["metin"])
        if m.get("kayit"):
            kart(m["kayit"])
        if m.get("kaynaklar"):
            st.html('<div class="kaynaklar"><b>Kaynaklar</b>' + "".join(
                f'<a href="{html.escape(k["link"], quote=True)}" target="_blank" rel="noopener">'
                f'{html.escape(k["tur"])}: {html.escape(k["baslik"])}</a>' for k in m["kaynaklar"]) + "</div>")
        if m.get("kaynak"):
            k = m["kaynak"]
            st.text(f"{k['baslik']}: {k['ozet']}…")
            st.link_button("Vikipedi'de aç", k["link"])
        if m.get("puanlar") and not eski:
            neden(m["puanlar"])


st.html("""<style>
.block-container{padding:3.6rem clamp(12px,3vw,40px) 7rem;max-width:1180px}
.bas{background:#A8231C;color:#fff;padding:clamp(20px,4vw,40px)}
.bas h1{color:#fff;font-size:clamp(34px,7vw,66px);line-height:1;margin:0;padding:0;font-weight:800;letter-spacing:-1px}
.bas p{margin:12px 0 0;font-size:clamp(17px,2vw,20px);max-width:44ch}
.serit{height:16px;background:linear-gradient(135deg,#F2B632 25%,transparent 25%) 0 0/16px 16px,linear-gradient(225deg,#F2B632 25%,transparent 25%) 0 0/16px 16px,#1F3A6E}
.yorum{background:#FFF6DF;border-left:4px solid #2A9DA8;border-radius:0 8px 8px 0;padding:10px 14px;overflow-wrap:anywhere}
.yorum.yanit{margin-left:28px;border-left-color:#F2B632}.yorum small{margin-left:8px;color:#6B5433}.yorum p{margin:4px 0 0;white-space:pre-wrap}
[class*=st-key-islem_]{padding-left:14px}[class*=st-key-islem_yanit_]{padding-left:42px}
.levha{margin-top:20px}.levha h2{font-size:clamp(24px,3.4vw,32px);font-weight:800;margin:0;padding:0;line-height:1.1}
.levha p{margin:4px 0 0;font-size:16px}
[class*=st-key-raf_]{background:linear-gradient(#5B3116,#7A4522 78%,#6B3A1A);padding:22px 18px 0;overflow-x:auto;align-items:flex-end;border-bottom:18px solid #9C6231;box-shadow:inset 0 14px 18px -10px #2A1306,0 8px 0 #4A230C}
[class*=st-key-kitap_]{position:relative;flex:none!important;width:164px!important}
.kitap{height:292px;background:#FFF6DC;color:#2A1714;border-left:10px solid #A8231C;border-radius:2px 5px 0 0;display:flex;flex-direction:column;overflow:hidden}
.st-key-raf_yapi .kitap{border-left-color:#1F3A6E}.st-key-raf_deprem .kitap{border-left-color:#2A1714}
.st-key-raf_motif .kitap,.st-key-raf_cinimotif .kitap{border-left-color:#F2B632}.st-key-raf_cini .kitap,.st-key-raf_arsiv .kitap{border-left-color:#2A9DA8}.st-key-raf_sandik .kitap{border-left-color:#2F6B4F}
.kapak{height:140px;flex:none;overflow:hidden;background:#EADBB0}
.desen{height:100%;min-height:140px;display:flex;align-items:center;justify-content:center;background:#EAD9AE;color:#5B3A1E;font-size:15px;font-weight:600}
.etiket{flex:1;padding:9px 10px;display:flex;flex-direction:column;gap:4px;overflow-wrap:anywhere}
.etiket b{font-size:16px;line-height:1.15}.etiket span{font-size:14px;line-height:1.25;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.etiket em{margin-top:auto;font-style:normal;font-size:14px;font-weight:700;color:#A8231C}
[class*=st-key-ac_]{position:absolute!important;inset:0;width:100%!important}
[class*=st-key-ac_] *{height:100%!important}[class*=st-key-ac_] button{opacity:0;width:100%;cursor:pointer}
[class*=st-key-kitap_]:hover .kitap{transform:translateY(-6px)}.kitap{transition:transform .15s}
[class*=st-key-kitap_]:focus-within .kitap{outline:4px solid #F2B632}
@media(prefers-reduced-motion:reduce){.kitap{transition:none}}
.acik{display:flex;flex-wrap:wrap;gap:20px;color:#2A1714}.acik .sol{flex:1 1 220px;display:flex;flex-direction:column;gap:10px;align-items:center}
.acik .sag{flex:1.4 1 280px;overflow-wrap:anywhere}.acik h2{font-size:30px;line-height:1.1;margin:0;padding:0;font-weight:800}
.acik .kunye{color:#A8231C;font-weight:600;margin:8px 0}.acik .hikaye{font-size:18px;line-height:1.55}.hikaye p{margin:0 0 12px}
.devam{background:#fff;color:#2A1714;border-radius:12px;padding:16px 18px;font-size:16.5px;line-height:1.55;overflow-wrap:anywhere}.devam h3{margin:0 0 8px;padding:0;font-size:22px}.devam p{margin:0 0 12px}.devam small{font-size:14px;color:#2F6B4F}.acik small{color:#2F6B4F;font-weight:600;font-size:14px}
.acik .desen{width:100%}
.st-key-nine_dugme{position:fixed;right:18px;bottom:56px;z-index:999;width:auto!important}
.st-key-nine_dugme button{background:#1F3A6E;color:#fff;border:3px solid #F2B632;border-radius:40px;padding:12px 22px;box-shadow:0 6px 16px #0005}
.st-key-nine_dugme button p{font-size:18px;font-weight:700}
.st-key-nine_pencere{position:fixed;right:12px;bottom:12px;z-index:1000;width:min(420px,calc(100vw - 24px))!important;max-height:calc(100dvh - 76px);overflow-y:auto;background:#FBE3A9;border:3px solid #1F3A6E;border-radius:16px;padding:12px;box-shadow:0 10px 34px #0007}
.kart{display:flex;flex-wrap:wrap;gap:10px;background:#fff;color:#2A1714;border-radius:12px;padding:10px}
.kart .yazi{flex:1 1 180px;min-width:0;overflow-wrap:anywhere;line-height:1.35}
.kart b{font-size:18px}.kart .sehir{color:#A8231C;font-weight:600;margin-left:8px}
.kart p{margin:4px 0}.kart small{color:#2F6B4F;font-weight:600;font-size:14px}
.puan{display:flex;align-items:center;gap:10px;margin:8px 0}
.puan span{flex:0 1 38%;overflow-wrap:anywhere}.puan i{position:relative;flex:1;height:16px;background:#EADBB0}
.puan b{display:block;height:100%;background:#1F3A6E}.puan u{position:absolute;top:-4px;width:2px;height:24px;background:#A8231C}
[data-testid=stFileUploaderDropzone] button{background:#A8231C;min-height:48px;width:100%}
[data-testid=stFileUploaderDropzone] button *{display:none}
[data-testid=stFileUploaderDropzone] button::after{content:"Fotoğraf çek ya da seç";color:#fff;font-size:17px;font-weight:700}
.kaynaklar{display:flex;flex-direction:column;gap:2px;font-size:15px;overflow-wrap:anywhere}.kaynaklar a{color:#1F3A6E;padding:5px 0}
.puan em{font-style:normal;font-weight:700}
</style>""")


NINE_RESMI = "data:image/jpeg;base64," + base64.b64encode(kucult(Image.open(NINE).convert("RGB"), 160)).decode()
st.html("""<style>
.st-key-nine_dugme button{padding:6px 24px 6px 6px}
.st-key-nine_dugme button::before,.st-key-nine_bas::before{content:"";flex:none;border-radius:50%;background:url("NINE") center/cover}
.st-key-nine_dugme button::before{width:62px;height:62px;margin-right:12px}
.st-key-nine_bas::before{width:56px;height:56px;border:3px solid #F2B632}
[data-testid=stChatMessage] img[alt="assistant avatar"]{width:42px;height:42px;border-radius:50%}
</style>""".replace("NINE", NINE_RESMI))


# ---------- Köşedeki sohbet (Nine) ----------
def nine_sohbeti():
    with st.container(key="nine_bas", horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        st.markdown("**Nine'ye sor**")
        if st.button("Kapat", key="nine_kapat"):
            S.sohbet_acik = False
            st.rerun()
    SON = 4  # telefonda düğmeler hep yakında kalsın diye eski mesajlar katlanır
    if len(S.mesajlar) > SON:
        with st.expander("Önceki konuşma"):
            for m in S.mesajlar[:-SON]:
                mesaj_goster(m, eski=True)
    for m in S.mesajlar[-SON:]:
        mesaj_goster(m)

    SECENEKLER = {
        "onay": ["Evet, bu", "Hayır, başka bir şey"],
        "bilgi": ["Var, anlatayım", "Ben de bilmiyorum"],
        "koken": ["Aileden kaldı ya da bizim", "Toprak altından çıktı"],
        "izin": ["Evet, ekle", "Hayır, ekleme"],
    }
    if S.adim in SECENEKLER:
        for kolon, y in zip(st.columns(2), SECENEKLER[S.adim]):
            kolon.button(y, on_click=sec, args=(y,), width="stretch", key=f"sec_{S.adim}_{y}",
                         type="primary" if y == SECENEKLER[S.adim][0] else "secondary")

    elif S.adim == "foto":
        yuklenen = st.file_uploader("Kendi eşyanı göster. Ne olursa olur, ortalayıp yakından çek.", type=["jpg", "jpeg", "png", "webp"],
                                    key=f"foto_{S.yukleme_no}")
        if yuklenen:
            S.yukleme_no += 1  # aynı fotoğraf ikinci kez işlenmesin
            try:
                foto = Image.open(yuklenen)
                foto.load()
            except (OSError, ValueError, Image.DecompressionBombError):
                st.error("Bu dosyayı açamadım. Başka bir fotoğraf dene.")
            else:
                with st.spinner("Dur bakayım…"):
                    foto_geldi(foto)
                st.rerun()
        soru = st.chat_input("Bir eser sor: Galata Kulesi…", max_chars=300)
        if soru:
            with st.spinner("Kaynaklara bakıyorum…"):
                soru_geldi(soru)
            st.rerun()
        st.caption("Soruların internette aranır, kişisel bilgi yazma.")
        with st.expander("Yanımda eşya yok, örnekle dene"):
            st.caption("Bunlar çizimdir, hikâyeleri kurgudur. Birini ekle, sonra başka açıdan göster: Nine tanıyacak mı?")
            eklenmis = {k.get("ornek") for k in kutuphane()["kayitlar"]}
            for sira in (list(ORNEKLER)[:2], list(ORNEKLER)[2:]):
                for kolon, dosya in zip(st.columns(2), sira):
                    ad = ORNEKLER[dosya][0]
                    foto = Image.open(yol("ornekler", f"{dosya}.png")).convert("RGB")
                    if dosya in eklenmis:
                        ad, foto = f"{ad}, başka açı", baska_aci(foto)
                    kolon.image(foto, width="stretch")
                    if kolon.button(ad, key=f"ornek_{dosya}", width="stretch"):
                        foto_geldi(foto, ornek=dosya)
                        st.rerun()

    else:  # yazılı cevap beklenen adımlar
        IPUCU = {"ad": ("Eserin adı", 60, "Mesela: babaannemin sandığı"),
                 "hikaye": ("Hikâyesi", 300, "Kimden kaldı, ne anlatırlardı?"),
                 "sehir": ("Şehir", 40, "Mesela: Bilecik")}
        etiket, sinir, ipucu = IPUCU[S.adim]
        with st.form(f"form_{S.adim}", clear_on_submit=True):
            cevap = st.text_input(etiket, max_chars=sinir, placeholder=ipucu)
            if st.form_submit_button("Gönder", type="primary") and cevap.strip():
                with st.spinner("Araştırıyorum…"):
                    yaz(cevap)
                st.rerun()
        if S.taslak.get("ornek"):
            hazir = ORNEKLER[S.taslak["ornek"]][1][S.adim]
            if st.button(f"Örnek cevap: {hazir}"):
                yaz(hazir)
                st.rerun()


# ---------- Kütüphane ----------
S.kitap_acik = False
kayitlar = kutuphane()["kayitlar"]
st.html('<div class="bas"><h1>Dijital Kültür Hafızası</h1><p>Bilinen, yitirilen ve kaydı olmayan mirasın kütüphanesi. '
        'Bir kitaba dokun, eserin hikâyesi açılsın.</p></div><div class="serit"></div>')

ara = st.text_input("Kütüphanede ara", placeholder="Galata Kulesi, çini, Konya…", max_chars=80)
secili = st.pills("Raflar", list(RAFLAR), format_func=lambda r: RAFLAR[r][0], label_visibility="collapsed")
aranan = " ".join(sadelestir(ara))
toplam = 0
for raf in RAFLAR:
    if secili and raf != secili:
        continue
    kitaplar = [k for k in kayitlar if k["raf"] == raf
                and aranan in " ".join(sadelestir(f"{k['ad']} {k['yer']} {k['sehir']} {k['donem']} {RAFLAR[k['raf']][0]} {k['hikaye']}"))]
    toplam += len(kitaplar)
    if kitaplar or (raf == "sandik" and not aranan):
        raf_ciz(raf, kitaplar)
if aranan and not secili:
    with st.spinner("Arşive bakıyorum…"):
        raftakiler = {" ".join(sadelestir(k["ad"])) for k in kayitlar}
        arsiv = [k for k in arsivden_getir(ara) if " ".join(sadelestir(k["ad"])) not in raftakiler]
    if arsiv:
        raf_ciz("arsiv", arsiv)
    elif not toplam:
        st.write("Bulamadım. Sende bu eser varsa Nine'ye fotoğrafını göster, birlikte ekleyelim.")

with st.expander("Nasıl çalışıyor?"):
    st.markdown("""
1. **Ön işleme:** Fotoğraf düzeltilir, ortasından kare kesilir.
2. **Özellik çıkarma:** MobileNetV3 fotoğrafı 576 sayıya çevirir.
3. **Benzerlik:** Bu sayılar kütüphanedeki kayıtlarla kosinüs benzerliğiyle karşılaştırılır.
4. **Karar:** Benzerlik düşükse “bilmiyorum” der ve sahibine sorar.
5. **Öğrenme:** Eklenen eser hemen rafa girer, benzeri gelince tanınır.
""")
    st.info("Bu bir demodur. Uzman onayı henüz yok. Eklenenler ortak hafızada durur, "
            "uygulama yeniden başlayınca silinir. Yorumlar da öyle. İki kişinin bildirdiği yorum gizlenir.")
    adres = (st.context.url or "").split("?")[0]
    if adres.startswith("https://"):
        st.write("Bu demoyu başka telefonda açmak için okut:")
        qr = io.BytesIO()
        segno.make(adres, error="m").save(qr, kind="png", scale=8, border=3)
        st.image(qr.getvalue(), width=220)



@st.fragment(run_every=5)
def kapaklari_bekle(bekleyen):
    """Yeni fotoğraf indikçe sayfayı tazeler. Biri kitap okurken ya da sohbetteyken araya girmez."""
    if sum(k.get("bekliyor", False) for k in kayitlar) != bekleyen:
        st.rerun()


bekleyen = sum(k.get("bekliyor", False) for k in kayitlar)
if bekleyen and not S.sohbet_acik and not S.kitap_acik:
    kapaklari_bekle(bekleyen)

if S.sohbet_acik:
    with st.container(key="nine_pencere"):
        nine_sohbeti()
else:
    with st.container(key="nine_dugme"):
        if st.button("Nine'ye sor"):
            S.sohbet_acik = True
            st.rerun()
