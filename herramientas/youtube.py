"""Genera el logo de perfil, el banner y la marca de agua del canal de YouTube (SVG + PNG) en brand/youtube/.

Uso (desde la raíz del proyecto):  python herramientas/youtube.py
Medidas: perfil 800x800 (YouTube lo recorta en círculo); marca de agua 150x150; banner 2560x1440, con todo el contenido
dentro de la zona segura central de 1544x422, la única que se ve en todos los dispositivos
(https://support.google.com/youtube/answer/10456525). En ordenador se ve además la franja a los lados: ahí van los iconos.
Fondo del banner: calles reales de Zaragoza (youtube-calles.json) y la trama de puntos de la guía.
Necesita: matplotlib, cairosvg.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "brand/infografias"))
import marca as M
import cairosvg
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

AQUI = Path(__file__).parents[1] / "brand/youtube"
CALLES = json.loads((Path(__file__).parent / "youtube-calles.json").read_text(encoding="utf-8"))
SIL_W = 100 / M.SILUETA_H  # ancho de la silueta por unidad de alto
W, H = 2560, 1440
SEGURA_W, SEGURA_H = 1544, 422
# Iconos de capas de la web, cada uno con el color de su familia (brand-guide.md, apartado 5): (icono, x, y)
ICONOS = [
    ("fuel", 130, 625), ("tree", 285, 800), ("wall", 420, 610),
    ("sinkhole", 2140, 800), ("pharmacy", 2280, 615), ("warn", 2430, 790),
    ("thermo", 560, 250), ("tower", 1290, 170), ("parking", 1950, 270),
    ("chart", 640, 1190), ("barrier", 1300, 1270), ("health", 1930, 1130),
]
RADIO = 58

def svg(w, h, cuerpo):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{cuerpo}</svg>'

def ancho(texto, tam, fuente):
    return TextPath((0, 0), texto, size=tam, prop=FontProperties(fname=str(fuente))).get_extents().x1

def icono(nombre, x, y):
    """SVG suelto de brand/iconos/ (glifo sobre círculo de su familia), centrado en (x, y)."""
    s = (AQUI.parent / f"iconos/{nombre}.svg").read_text(encoding="utf-8")
    lado = float(re.search(r'viewBox="0 0 ([\d.]+)', s)[1])
    dentro = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", s)
    atributos = " ".join(re.findall(r'(?:fill|stroke[\w-]*)="[^"]*"', re.match(r"<svg[^>]*>", s)[0]))
    return f'<g transform="translate({x - RADIO} {y - RADIO}) scale({2 * RADIO / lado:.4f})" {atributos}>{dentro}</g>'

def perfil(lado=800, ocupa=.58):
    """Como zaramapa-icono-marino, pero a sangre: sin esquinas transparentes que asomen al recortar."""
    alto = lado * ocupa
    return svg(lado, lado, f'<rect width="{lado}" height="{lado}" fill="{M.MARINO}"/>'
               + M.silueta((lado - alto * SIL_W) / 2, (lado - alto) / 2, alto))

def marca_agua(lado=150):
    """Icono marino redondo con fondo transparente: se lee sobre cualquier vídeo."""
    alto = lado * .62
    return svg(lado, lado, f'<circle cx="{lado/2:g}" cy="{lado/2:g}" r="{lado/2:g}" fill="{M.MARINO}"/>'
               + M.silueta(round((lado - alto * SIL_W) / 2, 1), round((lado - alto) / 2, 1), alto))

def banner():
    trazo = lambda n, color, grosor, op: (f'<path d="{CALLES[n]}" fill="none" stroke="{color}" stroke-width="{grosor}" '
                                         f'stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    puntos = "".join(f"M{x} {y}h.01" for y in range(20, H, 40) for x in range(20, W, 40))
    fondo = (f'<rect width="{W}" height="{H}" fill="{M.MARINO}"/>'
             + f'<path d="{puntos}" stroke="{M.CREMA}" stroke-width="5" stroke-opacity=".16" stroke-linecap="round"/>'
             + trazo("suave", M.CREMA, 4, .3) + trazo("media", M.CREMA, 6, .42))
    # Velo marino en el centro para que el logo y los textos se lean sobre las calles
    velo = (f'<defs><radialGradient id="velo" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" '
            f'gradientTransform="translate({W/2:g} {H/2:g}) scale(1060 520)">'
            f'<stop offset="0" stop-color="{M.MARINO}"/><stop offset=".62" stop-color="{M.MARINO}" stop-opacity=".96"/>'
            f'<stop offset="1" stop-color="{M.MARINO}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#velo)"/>')
    alto_s, tam, hueco = 300, 208, 56
    x_t = alto_s * SIL_W + hueco
    x0 = (W - x_t - ancho("ZaraMapa", tam, M.BRICOLAGE_XB)) / 2
    assert x0 >= (W - SEGURA_W) / 2 and alto_s <= SEGURA_H, "El contenido se sale de la zona segura"
    x_t += x0
    y0 = (H - alto_s) / 2
    return svg(W, H, fondo + velo + "".join(icono(*i) for i in ICONOS) + M.silueta(round(x0, 1), y0, alto_s)
               + M.trazado_texto("ZaraMapa", x_t, y0 + 158, tam, M.BRICOLAGE_XB, M.CREMA)
               + M.trazado_texto(M.ETIQUETA, x_t + 8, y0 + 232, 50, M.INTER_M, M.CREMA)
               + M.trazado_texto("www.zaramapa.es", x_t + 8, y0 + 296, 44, M.BRICOLAGE_B, M.AMARILLO))

AQUI.mkdir(exist_ok=True)
for n, s in {"youtube-perfil": perfil(), "youtube-banner": banner(), "youtube-marca-agua": marca_agua()}.items():
    (AQUI / f"{n}.svg").write_text(s, encoding="utf-8")
    cairosvg.svg2png(bytestring=s.encode(), write_to=str(AQUI / f"{n}.png"))
print("3 SVG generados")
