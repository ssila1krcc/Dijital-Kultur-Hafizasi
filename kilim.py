"""Hafıza kilimi: ziyaretçilerin eklediği eserlerin fotoğrafları tek kilimde yan yana durur."""
import base64
import io
from functools import lru_cache

from PIL import Image

KARE = 78


@lru_cache(maxsize=256)
def ufak(foto):
    """Kilimdeki kare için fotoğrafı küçültür."""
    resim = Image.open(io.BytesIO(foto)).convert("RGB")
    resim.thumbnail((240, 240))
    cikti = io.BytesIO()
    resim.save(cikti, "JPEG", quality=80)
    return base64.b64encode(cikti.getvalue()).decode()


def kilim(kayitlar, sutun=6):
    """Eklenen eserlerin fotoğraflarını tek kilimde yan yana dizer. Boş yerler yeni eser bekler."""
    b = KARE + 8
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
            s.append(f'<image x="{x}" y="{y}" width="{KARE}" height="{KARE}" preserveAspectRatio="xMidYMid slice" '
                     f'href="data:image/jpeg;base64,{ufak(kayitlar[i]["foto"])}"/>'
                     f'<rect x="{x}" y="{y}" width="{KARE}" height="{KARE}" fill="none" stroke="#F2B632" stroke-width="3"/>')
        else:
            s.append(f'<rect x="{x}" y="{y}" width="{KARE}" height="{KARE}" fill="none" '
                     f'stroke="#F2B632" stroke-width="2" stroke-dasharray="6 6" opacity=".7"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{g}" height="{h}" viewBox="0 0 {g} {h}">{"".join(s)}</svg>'
    veri = base64.b64encode(svg.encode()).decode()  # Streamlit ham SVG'yi siler, resim olarak gömüyoruz
    return f'<img src="data:image/svg+xml;base64,{veri}" alt="{len(kayitlar)} eserli hafıza kilimi" style="width:100%;display:block">'
