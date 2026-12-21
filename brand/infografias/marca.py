"""Identidad visual de ZaraMapa para las infografías (SVG).

Uso (desde la raíz del proyecto):
    python scripts/infografias/aplicar_marca.py public/assets/infografias/mi-infografia.svg

Añade a cualquier SVG de 864 × N: barra naranja superior, banda de marca inferior con el
texto «ZaraMapa - www.zaramapa.es». Los textos se convierten en trazados, así que se ven igual
en cualquier dispositivo sin instalar fuentes. Es idempotente: si el SVG ya lleva la marca, no
la duplica.
"""
import re
from pathlib import Path
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

# --- Paleta oficial (los mismos valores que tokens.css). Se edita solo en TechECS/zaramapa-marca: en ZaraMapa es una copia sincronizada
NARANJA, MARINO, AMARILLO, CREMA, CIELO = "#E05A36", "#1D233D", "#F7C06D", "#FCF7F2", "#8ECAE6"
NARANJA_OSCURO = "#B8431F"   # para texto naranja sobre crema (contraste AA)
GRIS = "#5B6270"             # texto secundario

# --- Fuentes: Bricolage Grotesque (títulos) e Inter (texto)
FUENTES = Path(__file__).parent / "fuentes"
BRICOLAGE_B = FUENTES / "BricolageGrotesque_48pt-Bold.ttf"
BRICOLAGE_XB = FUENTES / "BricolageGrotesque_48pt-ExtraBold.ttf"
INTER_R, INTER_M = FUENTES / "Inter_24pt-Regular.ttf", FUENTES / "Inter_24pt-Medium.ttf"
INTER_SB, INTER_B = FUENTES / "Inter_24pt-SemiBold.ttf", FUENTES / "Inter_24pt-Bold.ttf"

# --- Silueta del término municipal (cuerpo principal + exclave), viewBox 0 0 100 128.1
SILUETA_H = 128.5
SILUETA_D = "M0.3 78.1L0 77L2.4 74.1L2.3 70L4.5 65L0.8 58.8L0.4 57.4L0.9 56.7L6.2 53.3L8.5 50.5L9.3 50.5L10.2 51.4L10.2 54L11.3 56.5L13.4 58.5L17.6 59.9L22.4 58.8L24.2 57.5L24.9 55.6L28 55.1L29.2 53.8L30.1 53.8L32.1 55.7L32.2 56.7L31.2 58L29.7 57.7L29 57.9L28.1 59.6L26.8 60.3L26.6 61.1L28.3 63.3L32 64.6L33 64.4L34.5 62.4L36.4 63.4L37.3 63.4L39.6 60.3L40.8 56.6L40.7 56L35.2 51.4L32.9 48.4L25.7 44L20.5 38L15.1 35.6L10 35.4L9.3 34.4L11.8 29L11.6 24.3L12.4 23.3L12.8 21.8L16.9 17.5L17.7 15.3L17.2 12.5L17.9 11.6L21.4 9L27.4 7.6L29 4.5L30.9 3.2L32.4 3.1L36.8 0.8L38.4 1.7L39.5 1.6L40.5 0.2L41.6 0L42.2 0.5L46.1 9.3L47 13.4L54.7 21.8L54.3 22.8L51.9 24L46.8 34.9L47 37.4L47.7 38L50.6 38.1L55.3 40.2L58 39.2L58.8 39.4L63.1 51.1L69 54.1L69.6 53.9L71.9 52.2L73.8 47.5L74 44.8L73.2 42.7L74.8 39.2L74.7 38.3L73.8 37.3L73.9 36L74.5 35.3L75.6 35.7L75.9 37.4L80 38.3L86.8 36.8L88.6 36.1L96.5 41.2L96.7 42.5L95.8 44L94.1 45.1L92.3 45.8L92.3 48.9L92 49.5L86.8 50.5L85.8 51.9L83.7 53.1L81.2 53.3L76.7 55.2L75.6 57.6L74 58L72.2 59.8L71.9 61.6L73.1 64.3L73.8 69.8L75 71.1L81.1 73.6L82.1 75L81.9 75.7L79.2 78.8L78.8 81L76.8 82L75.2 85.1L75.3 85.8L76.4 87.2L76.1 89.3L78 90.9L77.6 92.9L83.1 95.5L87.2 98.5L92 100.1L93.7 101.9L96.9 103L99.9 106L100 107.1L97.5 110L97.9 110.8L99.5 111.6L99.8 112.1L99.1 114.3L99.6 117.4L98.9 118.2L97.2 118.4L92.7 115.4L89.4 115.3L77.1 126.1L72.2 128.4L71.5 128.5L68.6 125.5L67.5 123.2L65.7 122.3L61.8 118.2L60.9 118.2L58.9 119.8L53 119.6L52.6 119L52.4 116.4L47 111.6L47.2 109.9L46.9 108L47.8 106.9L48.3 105.5L46.2 101.9L46.3 99L46 98L46.5 96.4L47.7 95.1L48.4 95L50.8 97.1L52.2 97.3L52.7 96.9L54.2 93.8L53.9 92.5L50.7 89L49.7 88.8L47.3 89.9L39.6 102.5L38.5 102.9L28.9 95.9L27.8 93.2L28.4 90.4L26.1 85.5L23 85.6L21.2 84.9L11.7 78.1L8.2 78.1L5.3 79.1L2.3 78.4L1 78.6ZM1.1 110.4L1.6 108L2.8 105.5L4 104.8L5 104.8L6.8 105.6L8.1 107.5L9.3 107.6L10.5 108.3L10.7 108.9L10.3 109.7L10.4 110.8L10 111.5L9.5 111.7L7.8 111.2L3.7 111.5L1.7 111.2L1.3 110.9ZM55.2 73.6a4.4 4.4 0 1 0 8.8 0a4.4 4.4 0 1 0 -8.8 0Z"

MARCA_ID = "zaramapa-marca"
TEXTO_MARCA = "ZaraMapa - www.zaramapa.es"
ETIQUETA = "Cartografía y datos de Zaragoza"
BANDA = 72


def trazado_texto(texto, x, y, tam, fuente, relleno, ancla="start"):
    """Texto como <path> SVG. (x, y) = línea base. ancla: start | end | middle."""
    tp = TextPath((0, 0), texto, size=tam, prop=FontProperties(fname=str(fuente)))
    ext = tp.get_extents()
    dx = {"start": 0, "end": -ext.x1, "middle": -(ext.x0 + ext.x1) / 2}[ancla]
    cmd, i = [], 0
    v, c = tp.vertices, tp.codes
    while i < len(c):
        k = c[i]
        pt = lambda j: f"{x + dx + v[j][0]:.2f} {y - v[j][1]:.2f}"
        if k == 1:
            cmd.append("M" + pt(i)); i += 1
        elif k == 2:
            cmd.append("L" + pt(i)); i += 1
        elif k == 3:
            cmd.append("Q" + pt(i) + " " + pt(i + 1)); i += 2
        elif k == 4:
            cmd.append("C" + pt(i) + " " + pt(i + 1) + " " + pt(i + 2)); i += 3
        else:
            cmd.append("Z"); i += 1
    return f'<path fill="{relleno}" d="{"".join(cmd)}"/>'


def silueta(x, y, alto, relleno=NARANJA):
    k = alto / SILUETA_H
    return f'<g transform="translate({x} {y}) scale({k:.4f})"><path fill="{relleno}" fill-rule="evenodd" d="{SILUETA_D}"/></g>'


def bloque_marca(ancho, y0):
    """Banda de marca inferior que empieza en y0."""
    return (
        f'<rect x="0" y="{y0:g}" width="{ancho:g}" height="{BANDA}" fill="{MARINO}"/>'
        f'<rect x="0" y="{y0:g}" width="{ancho:g}" height="4" fill="{NARANJA}"/>'
        + silueta(48, y0 + 18, 38)
        + trazado_texto(TEXTO_MARCA, 48 + 33 + 14, y0 + 45, 21, BRICOLAGE_XB, CREMA)
        + trazado_texto(ETIQUETA, ancho - 48, y0 + 44, 13.5, INTER_M, AMARILLO, "end")
    )


ETIQUETA_MES = "INFOGRAFÍA DEL MES"


def ajusta(texto, fuente, tam_max, ancho_max):
    """Tamaño de fuente (≤ tam_max) con el que el texto cabe en ancho_max."""
    ext = TextPath((0, 0), texto, size=tam_max, prop=FontProperties(fname=str(fuente))).get_extents()
    return min(tam_max, tam_max * ancho_max / ext.x1)


def cabecera(ancho, linea1, linea2=None, descriptor=None):
    """Cabecera estándar de toda infografía: etiqueta «INFOGRAFÍA DEL MES», titular en Bricolage
    (1.ª línea ExtraBold hasta 41 pt; 2.ª línea Bold 25 pt) y descriptor opcional en Inter."""
    util = ancho - 96
    out = trazado_texto(ETIQUETA_MES, 48, 66, 12.5, INTER_B, NARANJA_OSCURO)
    out += trazado_texto(linea1, 48, 122, ajusta(linea1, BRICOLAGE_XB, 41, util), BRICOLAGE_XB, MARINO)
    if linea2:
        out += trazado_texto(linea2, 48, 162, ajusta(linea2, BRICOLAGE_B, 25, util), BRICOLAGE_B, MARINO)
    if descriptor:
        out += trazado_texto(descriptor, 48, 190, ajusta(descriptor, INTER_R, 14, util), INTER_R, GRIS)
    return out


# Colores de la versión anterior (noviembre de 2026) → paleta oficial
LEGADO = {"#faf6ef": CREMA, "#1b2a41": MARINO, "#c8553d": NARANJA, "#9ad0ec": CIELO}


def aplicar_marca(ruta, titular=None):
    """titular: (línea 1, línea 2 | None, descriptor | None) → añade la cabecera estándar."""
    ruta = Path(ruta)
    s = ruta.read_text(encoding="utf-8")
    if MARCA_ID in s:
        print(f"{ruta.name}: ya lleva la marca"); return
    for viejo, nuevo in LEGADO.items():
        s = re.sub(viejo, nuevo, s, flags=re.I)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    ancho, alto = float(m.group(1)), float(m.group(2))
    nuevo_alto = alto + BANDA
    s = s.replace(m.group(0), f'viewBox="0 0 {ancho:g} {nuevo_alto:g}"', 1)
    s = re.sub(r'(<svg[^>]*?\bheight=")([\d.]+)(pt|px)?(")', lambda t: f"{t.group(1)}{nuevo_alto:g}{t.group(3) or ''}{t.group(4)}", s, count=1)
    capa = (f'<g id="{MARCA_ID}"><rect x="0" y="0" width="{ancho:g}" height="12" fill="{NARANJA}"/>'
            + (cabecera(ancho, *titular) if titular else "")
            + bloque_marca(ancho, alto) + "</g>")
    s = s.replace("</svg>", capa + "\n</svg>")
    ruta.write_text(s, encoding="utf-8")
    print(f"{ruta.name}: marca aplicada ({ancho:g} × {nuevo_alto:g})")


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        aplicar_marca(a)
