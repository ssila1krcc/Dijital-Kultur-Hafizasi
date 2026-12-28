"""Hafıza kilimi: her eserin 576 sayısından kendine özel bir kilim motifi dokur."""
import base64

import numpy as np

RENKLER = ["#A8231C", "#1F3A6E", "#2F6B4F", "#7A4F00"]
N = 13  # motif 13x13 ilmek
_rastgele = np.random.RandomState(7).randn(60, 576)


def resim(svg, stil, aciklama=""):
    """Streamlit ham SVG'yi sildiği için motifi resim olarak gömer."""
    veri = base64.b64encode(svg.encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{veri}" alt="{aciklama}" style="{stil}">'


def motif(vektor, x=0, y=0, ilmek=6):
    """Benzer fotoğraf -> benzer sayılar -> benzer motif."""
    p = _rastgele @ vektor
    ana = RENKLER[int(np.argmax(p[50:54]))]
    ic = "#F2B632"
    parca = [f'<rect x="{x}" y="{y}" width="{N*ilmek}" height="{N*ilmek}" fill="#fff"/>']
    orta, sira = N // 2, {}
    for r in range(N):
        for c in range(N):
            a, b = sorted((abs(r - orta), abs(c - orta)))
            uzak = a + b
            if uzak > orta:
                dolu, renk = uzak == N - 1, ana
            elif uzak == orta or uzak == 0:
                dolu, renk = True, ana
            else:
                i = sira.setdefault((a, b), len(sira))
                dolu, renk = p[i] > -0.2, ana if p[i + 25] > 0 else ic
            if dolu:
                parca.append(
                    f'<rect x="{x+c*ilmek}" y="{y+r*ilmek}" width="{ilmek}" height="{ilmek}" fill="{renk}"/>'
                )
    return "".join(parca)


def tek_motif(vektor, boy=78):
    k = N * 6
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{k}" height="{k}" viewBox="0 0 {k} {k}">{motif(vektor)}</svg>'
    return resim(svg, f"width:{boy}px;height:{boy}px;flex:none", "Eserin motifi")


def kilim(kayitlar, sutun=6):
    """Bütün kayıtları tek kilimde yan yana dokur. Boş yerler yeni eser bekler."""
    b = N * 6 + 8
    satir = max(2, -(-(len(kayitlar) + 1) // sutun))
    g, h = sutun * b + 28, satir * b + 44
    s = [f'<rect y="8" width="{g}" height="{h-16}" fill="#A8231C"/>']
    for yy in (14, h - 22):
        s.append(f'<rect y="{yy}" width="{g}" height="8" fill="#1F3A6E"/>')
        s += [f'<path d="M{i} {yy+8}l6-8 6 8z" fill="#F2B632"/>' for i in range(0, g, 12)]
    s += [f'<path d="M{i} 0v8M{i} {h-8}v8" stroke="#8A4B22" stroke-width="2"/>' for i in range(3, g, 6)]
    for i in range(satir * sutun):
        x, y = 18 + (i % sutun) * b, 26 + (i // sutun) * b
        if i < len(kayitlar):
            s.append(motif(kayitlar[i]["vektorler"][0], x, y))
        else:
            s.append(f'<rect x="{x}" y="{y}" width="{N*6}" height="{N*6}" fill="none" '
                     f'stroke="#F2B632" stroke-width="2" stroke-dasharray="6 6" opacity=".7"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{g}" height="{h}" viewBox="0 0 {g} {h}">{"".join(s)}</svg>'
    return resim(svg, "width:100%;display:block", f"{len(kayitlar)} motifli hafıza kilimi")


def ad_vektoru(ad):
    """Fotoğrafı olmayan eserin kapağı için adından sabit bir desen üretir."""
    v = np.random.RandomState(sum(ord(c) * (i + 1) for i, c in enumerate(ad))).randn(576)
    return v / np.linalg.norm(v)
