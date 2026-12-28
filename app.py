"""Dijital Kültür Hafızası: konuşan kültürel miras kütüphanesi (demo)."""
import base64
import html
import io
import re
import threading

import requests
import segno
import streamlit as st
from PIL import Image, ImageOps

from beyin import EMIN_DEGILIM, TANIDIM, Beyin, karar, karsilastir, yol
from kilim import kilim, tek_motif

st.set_page_config(page_title="Dijital Kültür Hafızası", page_icon="🧶", layout="centered")
NINE = yol("ornekler", "nine.png")
EN_COK_KAYIT = 60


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


@st.cache_resource
def kutuphane():
    b = beyni_yukle()
    bilinenler = [
        ("elibelinde", "Elibelinde motifi", "Elleri belinde bir kadını anlatır. Annelik ve bereket demektir.", "Anadolu"),
        ("goz", "Göz motifi", "Nazardan korunmak için dokunur.", "Anadolu"),
        ("kopru", "Taş köprü", "Ayakta duran, bilinen yapılar için örnek kayıt.", "Örnek"),
    ]
    kayitlar = []
    for dosya, ad, hikaye, sehir in bilinenler:
        foto = Image.open(yol("ornekler", f"{dosya}.png"))
        kayitlar.append(dict(ad=ad, hikaye=hikaye, sehir=sehir, durum="Bilinen eser",
                             foto=kucult(foto), vektorler=[b.ozellik(foto)]))
    return {"kayitlar": kayitlar, "kilit": threading.Lock()}


@st.cache_data(ttl=3600, show_spinner=False)
def vikipedide_ara(konu):
    """Anlatılanı Vikipedi'de araştırır. Bulamazsa ya da internet yoksa None döner."""
    try:
        y = requests.get(
            "https://tr.wikipedia.org/w/api.php",
            params={"action": "query", "list": "search", "srsearch": konu, "srlimit": 1, "format": "json"},
            headers={"User-Agent": "DijitalKulturHafizasi/1.0 (ogrenci projesi)"}, timeout=5,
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


def nine(metin, **ek):
    S.mesajlar.append(dict(rol="assistant", metin=metin, **ek))


def ben(metin="", **ek):
    S.mesajlar.append(dict(rol="user", metin=metin, **ek))


if not S.mesajlar:
    nine("Hoş geldin! Sandıktan ne çıktı? Fotoğrafını yükle, bakayım.")


def foto_geldi(foto, ornek=None):
    kucuk = kucult(foto)
    ben("Bu ne?", foto=kucuk)
    v = beyni_yukle().ozellik(foto)
    puanlar = karsilastir(v, kutuphane()["kayitlar"])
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
        nine("Baktım, bu daha yüklenmemiş. **Bilmiyorum.** Senin bilgin var mı?", puanlar=ilk3)
        S.adim = "bilgi"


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
            yeni = dict(ad=t["ad"], hikaye=t["hikaye"], sehir=t["sehir"], foto=t["foto"],
                        durum="Aile anlatısı, uzman onayı bekliyor", vektorler=[t["vektor"]])
            k["kayitlar"].append(yeni)
    if dolu:
        nine("Demo kütüphanesi doldu, bunu ekleyemedim.")
    else:
        nine("**Kilime yeni bir ilmek attım.** Bu motif senin eserinin sayılarından dokundu. "
             "Şimdi aynı eseri **başka açıdan** çek, bakalım tanıyacak mıyım?", kayit=yeni)
    S.adim = "foto"


# ---------- Ekran ----------
def resim_html(veri, boy=84):
    return (f'<img src="data:image/jpeg;base64,{base64.b64encode(veri).decode()}" alt="" '
            f'style="width:{boy}px;height:{boy}px;object-fit:cover;border-radius:8px;flex:none">')


def kart(k):
    e = html.escape
    st.html(f'<div class="kart">{resim_html(k["foto"])}{tek_motif(k["vektorler"][0], 84)}'
            f'<div class="yazi"><b>{e(k["ad"])}</b><span class="sehir">{e(k["sehir"])}</span>'
            f'<p>{e(k["hikaye"])}</p><small>{e(k["durum"])}</small></div></div>')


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
        if m.get("kaynak"):
            k = m["kaynak"]
            st.text(f"{k['baslik']}: {k['ozet']}…")
            st.link_button("Vikipedi'de aç", k["link"])
        if m.get("puanlar") and not eski:
            neden(m["puanlar"])


st.html("""<style>
.block-container{padding-top:4.5rem;max-width:720px}
.bas{background:#A8231C;color:#fff;padding:18px 20px;border-radius:12px 12px 0 0}
.bas h1{color:#fff;font-size:clamp(30px,8vw,46px);line-height:1;margin:0;padding:0;font-weight:800;letter-spacing:-1px}
.bas p{margin:8px 0 0;font-size:17px}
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
.puan em{font-style:normal;font-weight:700}
</style>""")

kayitlar = kutuphane()["kayitlar"]
st.html(f'<div class="bas"><h1>Dijital Kültür Hafızası</h1><p>Bilmediğini uydurmayan, sana soran miras kütüphanesi</p></div>'
        f'{kilim(kayitlar)}')
st.caption(f"Hafıza kilimi: {len(kayitlar)} eser, {len(kayitlar)} motif. Her yeni eser kilime bir motif ekler.")

sohbet, liste, nasil = st.tabs(["Sohbet", "Kütüphane", "Nasıl çalışıyor?"])

with sohbet:
    SON = 5  # telefonda düğmeler hep yakında kalsın diye eski mesajlar katlanır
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
        yuklenen = st.file_uploader("Eseri ortala, yakından çek", type=["jpg", "jpeg", "png", "webp"],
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
        st.caption("Yanında eser yoksa örneklerden birini dene (çizimdir):")
        ORNEKLER = [("Ninemin kilimi", "kilim_ninemin"), ("Kristal bardak", "bardak"),
                    ("Aynı bardak, başka açı", "bardak_baska_aci")]
        with st.container(horizontal=True, gap="small"):
            for ad, dosya in ORNEKLER:
                with st.container(width=104, gap="small"):
                    st.image(yol("ornekler", f"{dosya}.png"), width=104)
                    if st.button(ad, key=f"ornek_{dosya}", width="stretch"):
                        foto_geldi(Image.open(yol("ornekler", f"{dosya}.png")), ornek=dosya)
                        st.rerun()

    else:  # yazılı cevap beklenen adımlar
        IPUCU = {"ad": ("Eserin adı", 60, "Kristal bardak"),
                 "hikaye": ("Hikâyesi", 300, "Dedemden miras kaldı. İngiliz kraliyet ailesinin bardağıymış."),
                 "sehir": ("Şehir", 40, "Bilecik")}
        etiket, sinir, ornek = IPUCU[S.adim]
        with st.form(f"form_{S.adim}", clear_on_submit=True):
            cevap = st.text_input(etiket, max_chars=sinir)
            if st.form_submit_button("Gönder", type="primary") and cevap.strip():
                with st.spinner("Araştırıyorum…"):
                    yaz(cevap)
                st.rerun()
        if str(S.taslak.get("ornek", "")).startswith("bardak"):
            if st.button(f"Örnek cevap: {ornek}"):
                yaz(ornek)
                st.rerun()

with liste:
    ara = st.text_input("Kütüphanede ara", placeholder="kilim, Bilecik…")
    bulunan = [k for k in reversed(kayitlar)
               if ara.casefold() in f"{k['ad']} {k['hikaye']} {k['sehir']}".casefold()]
    for k in bulunan:
        kart(k)
    if not bulunan:
        st.write("Buna uyan kayıt yok. Sende varsa sohbetten ekleyebilirsin.")

with nasil:
    st.markdown("""
1. **Ön işleme:** Fotoğraf düzeltilir, ortasından kare kesilir.
2. **Özellik çıkarma:** MobileNetV3 fotoğrafı 576 sayıya çevirir.
3. **Benzerlik:** Bu sayılar kütüphanedeki kayıtlarla kosinüs benzerliğiyle karşılaştırılır.
4. **Karar:** Benzerlik düşükse “bilmiyorum” der ve sahibine sorar.
5. **Öğrenme:** Eklenen eser hemen hafızaya girer, benzeri gelince tanınır.
""")
    st.info("Bu bir demodur. Uzman onayı ve dil modeli henüz yok. Eklenenler ortak hafızada durur, "
            "uygulama yeniden başlayınca silinir.")
    adres = (st.context.url or "").split("?")[0]
    if adres.startswith("https://"):
        st.write("Bu demoyu başka telefonda açmak için okut:")
        qr = io.BytesIO()
        segno.make(adres, error="m").save(qr, kind="png", scale=8, border=3)
        st.image(qr.getvalue(), width=220)
