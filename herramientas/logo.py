"""Genera el kit de logo de ZaraMapa (SVG + PNG) en brand/logo/.

Uso (desde la raíz del proyecto):  python herramientas/logo.py
Símbolo: contorno suavizado del término municipal de Zaragoza (límite oficial del
Ayuntamiento, IDEZar) con un punto recortado en la Plaza del Pilar, el centro de la ciudad.
Necesita: matplotlib, cairosvg.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "brand/infografias"))
import marca as M
import cairosvg

AQUI = Path(__file__).parents[1] / "brand/logo"
S = json.loads((Path(__file__).parent / "simbolo-origen.json").read_text())["B_limpio"]
SH, SW = S["h"], 100.0
cx, cy = S["pilar"]; R = 4.4
HUECO = f"M{cx-R:g} {cy:g}a{R} {R} 0 1 0 {2*R:g} 0a{R} {R} 0 1 0 {-2*R:g} 0Z"
D = S["d"] + HUECO

def simbolo(x, y, alto, color):
    k = alto / SH
    return f'<g transform="translate({x:g} {y:g}) scale({k:.5f})"><path fill="{color}" fill-rule="evenodd" d="{D}"/></g>'

def svg(w, h, cuerpo, fondo=None):
    f = f'<rect width="{w}" height="{h}" fill="{fondo}"/>' if fondo else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{f}{cuerpo}</svg>'

def horizontal(texto_color, simb_color, fondo=None, pad=24):
    alto = 128.5; tam = 108
    t = M.trazado_texto("ZaraMapa", pad + SW + 30, pad + alto * .5 + tam * .36, tam, M.BRICOLAGE_XB, texto_color)
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    ancho_t = TextPath((0, 0), 'ZaraMapa', size=tam, prop=FontProperties(fname=str(M.BRICOLAGE_XB))).get_extents().x1
    w = pad * 2 + SW + 30 + ancho_t
    return svg(round(w), round(alto + pad * 2), simbolo(pad, pad, alto, simb_color) + t, fondo)

def vertical(texto_color, simb_color, lema_color, fondo=None, pad=36):
    w, h = 560, 128.5 + 40 + 100 + 52 + pad * 2
    s = simbolo(w / 2 - SW / 2, pad, 128.5, simb_color)
    y = pad + 128.5 + 40 + 88
    t = M.trazado_texto("ZaraMapa", w / 2, y, 112, M.BRICOLAGE_XB, texto_color, "middle")
    l = M.trazado_texto("Cartografía y datos de Zaragoza", w / 2, y + 46, 25, M.INTER_M, lema_color, "middle")
    return svg(round(w), round(h), s + t + l, fondo)

def icono(fondo, simb_color, lado=512, redondeo=0.22, ocupa=.62):
    alto = lado * ocupa; x = (lado - alto * SW / SH) / 2; y = (lado - alto) / 2
    r = lado * redondeo
    return svg(lado, lado, f'<rect width="{lado}" height="{lado}" rx="{r:g}" fill="{fondo}"/>' + simbolo(x, y, alto, simb_color))

def simbolo_solo(color, pad=12):
    return svg(round(SW + pad * 2), round(SH + pad * 2), simbolo(pad, pad, SH, color))

V = {
 "zaramapa-logo-horizontal.svg": horizontal(M.MARINO, M.NARANJA),
 "zaramapa-logo-horizontal-sobre-marino.svg": horizontal(M.CREMA, M.NARANJA, M.MARINO),
 "zaramapa-logo-horizontal-marino.svg": horizontal(M.MARINO, M.MARINO),
 "zaramapa-logo-horizontal-blanco.svg": horizontal("#FFFFFF", "#FFFFFF", M.MARINO),
 "zaramapa-logo-vertical.svg": vertical(M.MARINO, M.NARANJA, M.NARANJA_OSCURO),
 "zaramapa-logo-vertical-sobre-marino.svg": vertical(M.CREMA, M.NARANJA, M.AMARILLO, M.MARINO),
 "zaramapa-simbolo.svg": simbolo_solo(M.NARANJA),
 "zaramapa-icono-marino.svg": icono(M.MARINO, M.NARANJA),
 "zaramapa-icono-naranja.svg": icono(M.NARANJA, M.CREMA),
 "favicon.svg": icono(M.MARINO, M.NARANJA, redondeo=.2, ocupa=.7),
 # Entorno de pruebas (zgz.techecs.eu): mismo símbolo sobre amarillo, para no confundirlo con producción (brand/brand-guide.md, «Entornos»)
 "favicon-pruebas.svg": icono(M.AMARILLO, M.MARINO, redondeo=.2, ocupa=.7),
 # Backoffice (admin.zaramapa.es): marino sobre naranja, combinación solo de ese entorno (brand/brand-guide.md, apartado 6)
 "favicon-admin.svg": icono(M.NARANJA, M.MARINO, redondeo=.2, ocupa=.7),
}
for n, s in V.items():
    (AQUI / n).write_text(s, encoding="utf-8")
    ancho = {"favicon.svg": 512}.get(n)
    cairosvg.svg2png(bytestring=s.encode(), write_to=str(AQUI / n.replace(".svg", ".png")), output_width=1200 if "logo" in n else 512)
fav = V["favicon.svg"]
for px in (32, 180, 192):
    cairosvg.svg2png(bytestring=fav.encode(), write_to=str(AQUI / f"favicon-{px}.png"), output_width=px, output_height=px)
cairosvg.svg2png(bytestring=V["favicon-pruebas.svg"].encode(), write_to=str(AQUI / "favicon-pruebas-32.png"), output_width=32, output_height=32)
print(len(V), "SVG generados")
