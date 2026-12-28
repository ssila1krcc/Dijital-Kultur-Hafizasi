"""Motif çizimleri. Fotoğraf yerine kapakta görünür, her biri 500x400 SVG."""
import math

K, L, Y, S, B, T = "#A8231C", "#1F3A6E", "#2F6B4F", "#F2B632", "#FFF6DC", "#2A9DA8"


def _kilim(zemin, ic, kenar=S):
    dis = "".join(f'<path d="M{x} 0l14 22 14-22zM{x} 400l14-22 14 22z" fill="{kenar}"/>' for x in range(0, 500, 28))
    return f'<path d="M0 0h500v400H0z" fill="{zemin}"/>{dis}{ic}'


def _cini(ic):
    kose = "".join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0h70Q60 60 0 70z" fill="{T}"/>'
                   f'<path d="M0 0h40Q34 34 0 40z" fill="{L}"/></g>'
                   for x, y, a in ((0, 0, 0), (500, 0, 90), (500, 400, 180), (0, 400, 270)))
    return f'<path d="M0 0h500v400H0z" fill="#FBFDFB"/>{kose}<path d="M8 8h484v384H8z" fill="none" stroke="{L}" stroke-width="5"/>{ic}'


def _ayna(yol, x=250):
    return f'{yol}<g transform="translate({2 * x} 0) scale(-1 1)">{yol}</g>'


def _cizgi(d, renk, kalin=22):
    return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{kalin}" stroke-linejoin="miter"/>'


def _yildiz(cx, cy, r, n, ic, renk, don=0):
    p = " ".join(f"{cx + (r if i % 2 == 0 else r * ic) * math.cos(math.pi * i / n + don):.1f},"
                 f"{cy + (r if i % 2 == 0 else r * ic) * math.sin(math.pi * i / n + don):.1f}" for i in range(2 * n))
    return f'<polygon points="{p}" fill="{renk}"/>'


def _lale(x, y, o=1.0, a=0):
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({o})"><path d="M0 60C-62 50-58-28-40-84-22-66-10-40 0-6 '
            f'10-40 22-66 40-84 58-28 62 50 0 60z" fill="{K}" stroke="{L}" stroke-width="5"/>'
            f'<path d="M0 60C-26 30-20-50 0-108 20-50 26 30 0 60z" fill="{K}" stroke="{L}" stroke-width="5"/>'
            f'<path d="M0 34C-8 10-6-24 0-52 6-24 8 10 0 34z" fill="#fff"/></g>')


def _karanfil(x, y, o=1.0, a=0):
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({o})"><path d="M-28 20L-92-30-66-70-22-90 22-90 66-70 92-30 28 20z" fill="{K}"/>'
            f'<path d="{"".join(f"M{-92 + i * 20.4:.0f} {-30 - 62 * math.sin(math.pi * i / 9):.0f}l-6-22 16 12 10-20 8 24z" for i in range(10))}" fill="{K}"/>'
            f'<path d="M0 16L-58-44M0 16L-24-66M0 16L24-66M0 16L58-44" stroke="#fff" stroke-width="6"/>'
            f'<path d="M-30 18Q0 70 30 18Q0 30-30 18z" fill="{Y}" stroke="{L}" stroke-width="4"/></g>')


def _hatayi():
    y = "".join(f'<path d="M250 215C{250 + 70 * s} 215 {250 + 150 * s} {150 - 10 * i} {250 + 130 * s - 34 * s * i} {90 - 14 * i}C{250 + 80 * s} {120 - 10 * i} {250 + 30 * s} 150 250 215z" '
                f'fill="{r}" stroke="{L}" stroke-width="5"/>' for i, r in enumerate((T, K, "#fff")) for s in (-1, 1))
    alt = "".join(f'<path d="M250 215C{250 + 60 * s} 215 {250 + 150 * s} 230 {250 + 160 * s} 290C{250 + 100 * s} 300 {250 + 30 * s} 280 250 215z" fill="{L}"/>' for s in (-1, 1))
    return (alt + y + f'<path d="M250 225C215 180 225 110 250 60 275 110 285 180 250 225z" fill="{S}" stroke="{L}" stroke-width="5"/>'
            f'<circle cx="250" cy="225" r="24" fill="{K}" stroke="{L}" stroke-width="5"/><path d="M250 250V360" stroke="{Y}" stroke-width="9"/>'
            + _ayna(f'<path d="M250 330C200 330 170 310 160 340 190 360 230 360 250 330z" fill="{Y}"/>'))


def _uc_top(x, y, r=34):
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="{L}"/><circle cx="{x + dx + 5}" cy="{y + dy - 6}" r="{r * .66}" fill="#fff"/>'
                   f'<circle cx="{x + dx + 8}" cy="{y + dy - 10}" r="{r * .36}" fill="{K}"/>' for dx, dy in ((0, -40), (-40, 30), (40, 30)))


CIZIMLER = {
    "kocboynuzu": _kilim(K, _cizgi("M250 330V96", B) + _ayna(_cizgi("M250 107H110V227H196V167H160", B))
                         + _ayna(_cizgi("M250 290H190V330", S))),
    "hayatagaci": _kilim(L, _cizgi("M250 350V70", B, 16) + _ayna("".join(_cizgi(f"M250 {y}L{250 - g} {y - 46}V{y - 76}", c, 15)
                         for y, g, c in ((300, 130, S), (240, 104, B), (180, 78, S), (130, 50, B))))
                         + f'<path d="M190 350h120v-16H190zM250 40l20 28-20 28-20-28z" fill="{S}"/>'),
    "akrep": _kilim(Y, f'<path d="M250 130l64 74-64 74-64-74z" fill="{B}"/><path d="M250 168l32 36-32 36-32-36z" fill="{K}"/>'
                    + _ayna(_cizgi("M206 170H130V120H176", B, 16) + _cizgi("M190 204H104V160", B, 16) + _cizgi("M206 238H130V290H176", B, 16))
                    + _cizgi("M250 278V336H300V310", S, 16) + _cizgi("M250 130V84", S, 16)),
    "pitrak": _kilim("#7A4F00", _yildiz(250, 200, 142, 12, .55, B) + _yildiz(250, 200, 88, 12, .6, K) + _yildiz(250, 200, 40, 4, .5, S)),
    "suyolu": _kilim(L, "".join(_cizgi("M-30 {0}".format(y) + "h50v-46h50v46" * 6, c, 16) for y, c in ((130, B), (222, S), (314, B)))),
    "sacbagi": _kilim(K, f'<path d="M250 200L150 92h200zM250 200L150 308h200z" fill="{B}"/><path d="M250 162l-46-50h92zM250 238l-46 50h92z" fill="{L}"/>'
                      + _ayna("".join(_cizgi(f"M150 {y}H92", S, 12) for y in (98, 124, 276, 302)) + _cizgi("M206 200H120V160M120 200V240", B, 14))),
    "lale": _cini(_cizgi("M250 370C250 300 250 260 250 220", Y, 9) + _ayna(_cizgi("M250 366C200 330 160 300 140 250", Y, 8)
                  + f'<path d="M250 350C190 340 120 350 76 300 140 290 210 310 250 350z" fill="{Y}"/>' + _lale(132, 190, .8, -18)) + _lale(250, 170, 1.25)),
    "karanfil": _cini(_cizgi("M250 372V210", Y, 9) + _ayna(_cizgi("M250 360C190 330 150 300 130 240", Y, 8)
                      + f'<path d="M250 330C220 320 200 300 196 270 226 276 246 300 250 330z" fill="{Y}"/>' + _karanfil(122, 196, .68, -20)) + _karanfil(250, 168, 1.12)),
    "hatayi": _cini(_hatayi()),
    "rumi": _cini(_ayna(f'<path d="M250 350C150 350 70 280 84 180 92 110 170 80 206 130 232 170 190 214 158 190 176 176 172 152 150 156 116 164 118 230 '
                        f'160 262 200 292 240 270 250 220z" fill="{L}"/><path d="M250 200C222 160 224 100 250 50z" fill="{K}"/>'
                        f'<path d="M150 300C130 320 100 330 74 322 96 304 118 296 134 276z" fill="{T}"/>')
                  + f'<circle cx="250" cy="248" r="16" fill="{S}"/>'),
    "cintemani": _cini("".join(_uc_top(x, y) for x, y in ((130, 130), (370, 130), (250, 300)))
                       + "".join(f'<path d="M{x} {y}q22-26 44 0t44 0 44 0q-22 34-44 14t-44 0-44-14z" fill="{K}"/>' for x, y in ((184, 196), (64, 256), (304, 256), (184, 70)))),
    "saz": _cini(_cizgi("M90 330C200 340 330 290 400 90", L, 5) + f'<path d="M84 336C120 200 250 90 420 70 404 110 420 130 384 150 396 180 372 196 346 200 '
                 f'352 232 320 250 290 246 290 280 250 292 222 280 206 316 140 340 84 336z" fill="{T}" stroke="{L}" stroke-width="6"/>'
                 + _cizgi("M96 330C190 290 320 200 406 82", "#fff", 7) + _lale(140, 130, .55, -30)
                 + _yildiz(380, 310, 44, 6, .55, K) + f'<circle cx="380" cy="310" r="13" fill="{S}"/>'),
    "kartal": f'<path d="M0 0h500v400H0z" fill="{T}"/>' + _yildiz(250, 200, 200, 8, .765, "#F7F3E6", math.pi / 8)
              + _ayna(f'<path d="M250 140C244 110 226 92 200 92 184 92 172 102 168 118L190 116C200 118 206 128 208 144 176 140 150 160 140 200 '
                      f'136 226 142 250 152 268L164 240 172 280 186 246 196 288 210 250C216 270 214 300 196 326L222 318 232 340 250 306z" fill="{L}"/>'
                      f'<circle cx="198" cy="106" r="5" fill="#fff"/>') + f'<path d="M250 170l22 34-22 40-22-40z" fill="{S}"/>',
    "yildiz": f'<path d="M0 0h500v400H0z" fill="{T}"/>' + "".join(_yildiz(x, y, 92, 8, .765, c, math.pi / 8) + _yildiz(x, y, 50, 8, .5, S, math.pi / 8)
              for x, y, c in ((85, 115, L), (250, 115, "#F7F3E6"), (415, 115, L), (85, 285, "#F7F3E6"), (250, 285, L), (415, 285, "#F7F3E6"))),
    "boga": f'<path d="M0 0h500v400H0z" fill="#D9A864"/><path d="M150 70h200l-14 40c90 60 100 180 0 250H164c-100-70-90-190 0-250z" fill="#F7E3BC" stroke="#8C3A1E" stroke-width="8"/>'
            + _ayna(_cizgi("M250 206H190C150 206 140 170 164 148", "#A23A1D", 20)) + '<path d="M206 200h88l-20 90h-48z" fill="#A23A1D"/>'
              '<circle cx="230" cy="232" r="7" fill="#F7E3BC"/><circle cx="270" cy="232" r="7" fill="#F7E3BC"/><path d="M168 326h164M160 126h180" stroke="#A23A1D" stroke-width="12"/>',
}


def svg(kod):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="500" height="400" viewBox="0 0 500 400">{CIZIMLER[kod]}</svg>'
