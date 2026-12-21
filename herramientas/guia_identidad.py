"""Genera la guía de identidad visual de ZaraMapa (SVG + PNG) con las fuentes oficiales:
Bricolage Grotesque (títulos) e Inter (resto). Los textos se convierten en trazados.
Uso (desde la raíz del proyecto):  python herramientas/guia_identidad.py [captura_escritorio.png captura_movil.png]
Necesita: matplotlib, cairosvg, pillow.
"""
import base64, io, sys
from pathlib import Path
from PIL import Image
import cairosvg
sys.path.insert(0, str(Path(__file__).parents[1] / "brand/infografias"))
import marca as M

AQUI = Path(__file__).parents[1] / "brand"
W, H = 768, 1376 + 988 + 524 + 190
t = M.trazado_texto
o = []  # elementos SVG

def txt(x, y, s, fuente, tam, color=M.MARINO, ancla="start"): o.append(t(s, x, y, tam, fuente, color, ancla))

def img(ruta, w, h, x, y, rx):
    im = Image.open(ruta).convert("RGB"); im = im.resize((w * 2, h * 2))
    b = io.BytesIO(); im.save(b, "JPEG", quality=85)
    cid = f"c{len(o)}"
    o.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
             f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" clip-path="url(#{cid})" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>')

# ---------- fondo
o.append(f'<rect width="{W}" height="{H}" fill="{M.CREMA}"/>')

# ---------- logo: silueta + wordmark + marcas de registro
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
tam = 104
ext = TextPath((0, 0), "ZaraMapa", size=tam, prop=FontProperties(fname=str(M.BRICOLAGE_XB))).get_extents()
ancho_logo = 138 + ext.x1; x0 = (W - ancho_logo) / 2; base = 190
o.append(M.silueta(x0, base - 128, 150))
xt = x0 + 138
txt(xt, base, "ZaraMapa", M.BRICOLAGE_XB, tam, M.MARINO)
cap = TextPath((0, 0), "Z", size=tam, prop=FontProperties(fname=str(M.BRICOLAGE_XB))).get_extents()
zx, zt = xt + cap.x1 + 6, base - cap.y1
def mira(x, y, r=9):
    return (f'<g stroke="{M.NARANJA}" stroke-width="1.4" fill="none"><line x1="{x - r}" y1="{y}" x2="{x + r}" y2="{y}"/><line x1="{x}" y1="{y - r}" x2="{x}" y2="{y + r}"/></g>')
o.append(mira(zx, zt - 10)); o.append(mira(zx, base + 6))
px = xt + ext.x1 - 56
o.append(f'<g stroke="{M.NARANJA}" stroke-width="1.4"><line x1="{px - 70}" y1="{base - 52}" x2="{px + 62}" y2="{base - 52}"/><circle cx="{px}" cy="{base - 52}" r="6" fill="none"/></g>')
o.append(mira(px, base - 52, 10))
txt(W / 2, 262, "Cartografía y datos de Zaragoza", M.INTER_M, 27, M.MARINO, "middle")

# ---------- paleta
txt(48, 346, "Paleta de colores", M.BRICOLAGE_B, 27)
for i, (hexa, rgb) in enumerate([(M.NARANJA, (224, 90, 54)), (M.MARINO, (29, 35, 61)), (M.AMARILLO, (247, 192, 109)), (M.CREMA, (252, 247, 242)), (M.CIELO, (142, 202, 230))]):
    cx = 96 + i * 144
    o.append(f'<circle cx="{cx}" cy="424" r="50" fill="{hexa}"' + (f' stroke="#CFC6B8" stroke-width="1.2"' if hexa == M.CREMA else "") + "/>")
    txt(cx, 506, hexa, M.INTER_SB, 18, M.MARINO, "middle")
    txt(cx, 528, f"RGB: {rgb[0]}, {rgb[1]}, {rgb[2]}", M.INTER_R, 12.5, M.GRIS, "middle")

# ---------- tipografía
txt(48, 596, "Tipografía", M.BRICOLAGE_B, 27)
txt(48, 664, "Bricolage Grotesque Bold", M.BRICOLAGE_B, 47)
txt(48, 722, "Inter Medium", M.INTER_M, 38)
from matplotlib.textpath import TextPath as TP
w_im = TP((0, 0), "Inter Medium", size=38, prop=FontProperties(fname=str(M.INTER_M))).get_extents().x1
txt(48 + w_im + 14, 722, "·  Regular", M.INTER_R, 38)
txt(48, 760, "Títulos: Bricolage Grotesque  ·  Resto del texto: Inter", M.INTER_R, 14, M.GRIS)

# ---------- elementos gráficos
txt(48, 820, "Elementos gráficos", M.BRICOLAGE_B, 27)
ROJO, ARENA, MARRON = "#B8431F", "#E7C98F", "#8A5A2B"
def pin(cx, cy, s, c=ROJO):  # chincheta de mapa (24 × 24 → s)
    k = s / 24
    return (f'<g transform="translate({cx - 12 * k:.1f} {cy - 22 * k:.1f}) scale({k:.3f})"><path fill="{c}" d="M12 0C7.6 0 4 3.6 4 8c0 5.8 8 14 8 14s8-8.2 8-14c0-4.4-3.6-8-8-8z"/><circle cx="12" cy="8" r="3.2" fill="{M.CREMA}"/></g>')
def mapa(cx, cy, w, c1=ARENA, c2="#D9B06A"):  # mapa plegado
    h = w * .55; x = cx - w / 2; y = cy - h / 2
    return (f'<g stroke="#8A6A3A" stroke-width="1.2" stroke-linejoin="round"><polygon points="{x},{y + h * .2} {x + w / 3},{y} {x + w / 3},{y + h * .8} {x},{y + h}" fill="{c1}"/>'
            f'<polygon points="{x + w / 3},{y} {x + 2 * w / 3},{y + h * .2} {x + 2 * w / 3},{y + h} {x + w / 3},{y + h * .8}" fill="{c2}"/>'
            f'<polygon points="{x + 2 * w / 3},{y + h * .2} {x + w},{y} {x + w},{y + h * .8} {x + 2 * w / 3},{y + h}" fill="{c1}"/></g>')
def brujula(cx, cy, r, anillo=MARRON, fondo=ARENA, aguja=ROJO):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fondo}" stroke="{anillo}" stroke-width="{r * .12:.1f}"/>'
            f'<polygon points="{cx},{cy - r * .66} {cx + r * .2},{cy} {cx - r * .2},{cy}" fill="{aguja}"/><polygon points="{cx},{cy + r * .66} {cx + r * .2},{cy} {cx - r * .2},{cy}" fill="{M.MARINO}"/><circle cx="{cx}" cy="{cy}" r="{r * .07:.1f}" fill="{M.CREMA}"/>')
o.append(mapa(78, 922, 70)); o.append(pin(78, 918, 34))
o.append(mapa(180, 922, 80, "#E9E1D0", "#D0C5AE")); o.append(pin(180, 912, 34))
o.append(brujula(284, 918, 36))
o.append(mapa(78, 1032, 66, "#E5E1DA", "#CFC8BC")); o.append(pin(78, 1018, 30, "#C9852F"))
o.append(pin(180, 1018, 30))
o.append(f'<g><rect x="132" y="1034" width="96" height="9" fill="#E0B27A" stroke="#8A5A2B" stroke-width="1"/><rect x="132" y="1034" width="32" height="9" fill="{ROJO}"/><rect x="164" y="1034" width="32" height="9" fill="#F0D2A0"/></g>')
for tx, ty, s in ((134, 1060, "0"), (166, 1060, "5"), (198, 1060, "10"), (226, 1060, "15")): txt(tx, ty, s, M.INTER_R, 9, M.GRIS, "middle")
o.append(brujula(284, 1030, 36, "#8E3B2A", "#F3EAD8", "#8E3B2A"))
# contorno del término
o.append(f'<g transform="translate(338 878) scale({160 / 100:.3f})" fill="none" stroke="{M.MARINO}" stroke-width="{1.5 / 1.6:.2f}" stroke-linejoin="round"><path d="{M.SILUETA_D}"/></g>')
# tramas
def trama(x, y, tipo):
    s = 78; g = [f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none"/>']
    if tipo in ("rej1", "rej2"):
        n = 8 if tipo == "rej1" else 13; paso = s / n
        for i in range(n + 1):
            g.append(f'<line x1="{x + i * paso:.1f}" y1="{y}" x2="{x + i * paso:.1f}" y2="{y + s}" stroke="{M.MARINO}" stroke-width="{1 if tipo == "rej1" else .8}"/><line x1="{x}" y1="{y + i * paso:.1f}" x2="{x + s}" y2="{y + i * paso:.1f}" stroke="{M.MARINO}" stroke-width="{1 if tipo == "rej1" else .8}"/>')
    else:
        n = 11 if tipo == "pun1" else 17; paso = s / n; r = 1.5 if tipo == "pun1" else 1.0
        for i in range(n + 1):
            for j in range(n + 1): g.append(f'<circle cx="{x + i * paso:.1f}" cy="{y + j * paso:.1f}" r="{r}" fill="{M.MARINO}"/>')
    return "".join(g)
for (x, y, k) in ((538, 868, "rej1"), (634, 868, "rej2"), (538, 972, "pun1"), (634, 972, "pun2")): o.append(trama(x, y, k))

# ---------- aplicaciones
txt(48, 1128, "Aplicaciones", M.BRICOLAGE_B, 27)
cap_esc = sys.argv[1] if len(sys.argv) > 1 else None; cap_mov = sys.argv[2] if len(sys.argv) > 2 else None
# portátil
o.append(f'<ellipse cx="206" cy="1346" rx="190" ry="7" fill="#000" opacity=".12"/>')
o.append(f'<rect x="58" y="1160" width="296" height="176" rx="9" fill="#23262F"/><rect x="66" y="1168" width="280" height="160" rx="3" fill="{M.CREMA}"/>')
if cap_esc: img(cap_esc, 280, 160, 66, 1168, 3)
o.append(f'<path d="M26 1336 h360 l-14 12 h-332 z" fill="#B9BDC6"/><rect x="170" y="1336" width="72" height="4" rx="2" fill="#9AA0AB"/>')
# móvil
o.append(f'<rect x="386" y="1156" width="92" height="190" rx="15" fill="#15181F"/><rect x="391" y="1161" width="82" height="180" rx="11" fill="{M.CREMA}"/>')
if cap_mov: img(cap_mov, 82, 180, 391, 1161, 11)
o.append(f'<rect x="418" y="1165" width="18" height="5" rx="2.5" fill="#15181F"/>')
# libretas (vegana marrón y marino) con el logo en relieve
def libreta(x, y, w, h, cuerpo, lomo, banda, relieve):
    o.append(f'<rect x="{x + 7}" y="{y + 9}" width="{w}" height="{h}" rx="7" fill="#000" opacity=".15"/>'
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{cuerpo}"/><rect x="{x}" y="{y}" width="10" height="{h}" rx="4" fill="{lomo}"/>'
             f'<rect x="{x + w - 22}" y="{y}" width="8" height="{h}" fill="{banda}"/>')
    o.append(M.silueta(x + w / 2 - 14, y + h * .30, 38, relieve))
    txt(x + w / 2 - 4, y + h * .30 + 62, "ZaraMapa", M.BRICOLAGE_B, 14, relieve, "middle")
libreta(618, 1156, 108, 164, "#1F3350", "#16253B", "#E05A36", "#3C5578")
libreta(526, 1180, 108, 164, "#A5522F", "#8A4122", "#7E2F1A", "#84401F")

# ---------- biblioteca de iconos (brand/iconos.js)
import iconos as GI
IC = GI.cargar()
y0 = 1376
o.append(f'<rect x="0" y="{y0 - 14}" width="{W}" height="2" fill="{M.NARANJA}" opacity=".35"/>')
txt(58, y0 + 24, "Biblioteca de iconos", M.BRICOLAGE_XB, 26, M.MARINO)
txt(58, y0 + 46, "Trazo de 2 px en rejilla de 24, extremos redondeados, glifo sobre círculo de marca. Un color por familia, solo de la paleta principal (brand-guide.md, 5).", M.INTER_R, 9.5, M.GRIS)
FAMILIAS = [("Naranja · Tráfico, vehículo propio e incidencias", ["fuel", "plug", "parking", "truck", "camera", "warn", "stop", "barrier", "flame", "walk"]),
            ("Marino · Transporte público y movilidad", ["bus", "tram", "train", "station", "rail", "card", "bike", "bikepark", "moto", "taxi"]),
            ("Azul cielo · Servicios y salud", ["pharmacy", "health", "school", "cart", "sport", "book", "tree", "antenna"]),
            ("Azul cielo · Clima y agua", ["storm", "thermo", "air", "wave", "snow"]),
            ("Amarillo · Explorar: lugares, territorio e historia", ["pin", "compass", "sinkhole", "wall", "bank", "chart", "village", "flag"]),
            ("Amarillo · Explorar: patrimonio y culto", ["tower", "gate", "church", "mosque", "synagogue", "temple"])]
NOMBRE_CAPA = {"wave": "Inundable", "snow": "Refugio climático", "book": "Biblioteca", "bank": "Patrimonio", "chart": "Datos", "compass": "Término municipal", "air": "Calidad aire"}
for f, (titulo, claves) in enumerate(FAMILIAS):  # una fila por familia
    fy = y0 + 64 + f * 108
    txt(58, fy + 8, titulo, M.INTER_SB, 10, M.MARINO)
    for i, k in enumerate(claves):
        cx, cy = 58 + i * 55, fy + 18
        bg = IC["E"][k]["bg"]; fg = M.MARINO if bg in ("#F7C06D", "#8ECAE6") else "#FFFFFF"
        o.append(f'<circle cx="{cx + 22}" cy="{cy + 22}" r="22" fill="{bg}" stroke="{M.CREMA}" stroke-width="2"/>'
                 f'<g transform="translate({cx + 9} {cy + 9}) scale(1.0833)" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC["G"][k]}</g>')
        txt(cx + 22, cy + 60, NOMBRE_CAPA.get(k, GI.NOMBRES[k]), M.INTER_M, 7.5, M.MARINO, "middle")

y1 = y0 + 64 + 6 * 108 + 18
txt(58, y1, "Iconos de interfaz", M.BRICOLAGE_XB, 18, M.MARINO)
txt(58, y1 + 20, "Menú, botones, avisos y páginas: mismo trazo, en marino o naranja oscuro sobre crema, o en blanco sobre fondo de color.", M.INTER_R, 10, M.MARINO)
ui = ["bell", "book", "info", "calendar", "bolt", "target", "phone", "bank", "chart", "play", "check", "close", "arrow", "map", "layers", "compass", "image"]
for i, k in enumerate(ui):
    cx, cy = 58 + (i % 10) * 65, y1 + 36 + (i // 10) * 92
    bg = M.MARINO
    o.append(f'<circle cx="{cx + 24}" cy="{cy + 24}" r="24" fill="{bg}" stroke="{M.CREMA}" stroke-width="2"/>'
             f'<g transform="translate({cx + 10} {cy + 10}) scale(1.1667)" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC["G"][k]}</g>')
    txt(cx + 24, cy + 66, {"compass": "Menú", "layers": "Capas", "image": "Satélite"}.get(k, GI.NOMBRES[k]), M.INTER_M, 8, M.MARINO, "middle")

# ---------- colores de apoyo, escalas para datos y estados (lo que usan la web y las capas, además de la paleta principal)
y2 = 1376 + 988
o.append(f'<rect x="0" y="{y2 - 14}" width="{W}" height="2" fill="{M.NARANJA}" opacity=".35"/>')
txt(58, y2 + 24, "Colores de apoyo", M.BRICOLAGE_XB, 26, M.MARINO)
txt(58, y2 + 46, "Derivados de la paleta. Para botones, textos secundarios, bordes y fondos suaves, y como categorías extra de una capa cuando no basta la paleta principal.", M.INTER_R, 9.5, M.GRIS)
APOYO = [("#C4421F", "Naranja oscuro", "Botones"), ("#B8431F", "Naranja texto", "Sobre crema (AA)"), ("#8E2F12", "Granate", "Máximo de escalas"),
         ("#4C9CC0", "Cielo oscuro", "Bordes de agua"), ("#3B7EA1", "Azul río", "Ríos y agua"), ("#5B6270", "Gris texto", "Texto secundario"),
         ("#8A90A0", "Gris", "Inactivo o cerrado"), ("#F3ECE3", "Arena", "Chips y botones"), ("#EADFD3", "Línea", "Separadores"), ("#D99A3A", "Amarillo oscuro", "Bordes amarillos")]
for i, (hexa, nom, uso) in enumerate(APOYO):
    cx = 58 + (i % 5) * 132 + 22; cy = y2 + 92 + (i // 5) * 82
    o.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{hexa}"' + (' stroke="#CFC6B8" stroke-width="1"' if hexa in ("#F3ECE3", "#EADFD3") else "") + "/>")
    txt(cx + 32, cy - 6, nom, M.INTER_SB, 10.5, M.MARINO); txt(cx + 32, cy + 8, hexa, M.INTER_M, 9.5, M.MARINO); txt(cx + 32, cy + 21, uso, M.INTER_R, 8.5, M.GRIS)
txt(58, y2 + 222, "Propuesta abierta: unificar los tonos casi iguales (naranjas oscuros, azules oscuros, arena y línea) y retirar el amarillo oscuro. Detalle en brand-guide.md, apartado 9.", M.INTER_R, 8.5, M.GRIS)

y3 = y2 + 266
txt(58, y3, "Escalas para datos", M.BRICOLAGE_XB, 18, M.MARINO)
def escala(x, y, nombre, cols):
    txt(x, y, nombre, M.INTER_SB, 10, M.MARINO)
    for j, c in enumerate(cols):
        o.append(f'<rect x="{x + j * 44}" y="{y + 8}" width="44" height="22" fill="{c}"/>')
    txt(x, y + 44, "  ·  ".join(cols), M.INTER_R, 8, M.GRIS)
escala(58, y3 + 24, "Secuencial cálida (densidad, intensidad)", ["#FCE9BC", "#F7C06D", "#F0974F", "#E05A36", "#8E2F12"])
escala(58, y3 + 92, "Frío a calor (de menos a más)", ["#8ECAE6", "#D6E9EE", "#F7C06D", "#E05A36", "#8E2F12"])
txt(330, y3 + 24, "Estados", M.INTER_SB, 10, M.MARINO)
EST = [("#1D233D", "#FFFFFF", "Abierto o disponible"), ("#F7C06D", M.MARINO, "Por confirmar"), ("#8A90A0", "#FFFFFF", "Cerrado o sin servicio")]
for j, (bg, fg, t_) in enumerate(EST):
    o.append(f'<circle cx="{342}" cy="{y3 + 44 + j * 24}" r="8" fill="{bg}"/>'); txt(356, y3 + 48 + j * 24, t_, M.INTER_R, 9.5, M.MARINO)
FON = [("#E4F2F9", "Bien"), ("#FDEBCB", "Atención"), ("#FADAD0", "Mal")]
for j, (bg, t_) in enumerate(FON):
    o.append(f'<rect x="{500 + j * 76}" y="{y3 + 34}" width="70" height="22" rx="11" fill="{bg}"/>'); txt(535 + j * 76, y3 + 49, t_, M.INTER_M, 9, M.MARINO, "middle")
txt(500, y3 + 72, "Fondos de aviso en fichas y chips", M.INTER_R, 8.5, M.GRIS)
txt(330, y3 + 110, "Mapas con más de 5 categorías: primero la paleta principal y después los colores de apoyo;", M.INTER_R, 8.5, M.GRIS)
txt(330, y3 + 123, "cada categoría lleva además su icono. Nunca un color fuera de la guía.", M.INTER_R, 8.5, M.GRIS)

y4 = y3 + 170
txt(58, y4, "Excepción: panel de Cercanías", M.BRICOLAGE_XB, 18, M.MARINO)
o.append(f'<rect x="58" y="{y4 + 14}" width="220" height="44" rx="8" fill="#0A0C0B" stroke="#2A2F2C" stroke-width="3"/>')
o.append(f'<rect x="70" y="{y4 + 26}" width="28" height="20" rx="2" fill="#C9E44B"/>')
txt(84, y4 + 41, "C1", M.INTER_B, 11, "#0A0C0B", "middle")
txt(108, y4 + 41, "CASETAS", M.INTER_SB, 13, "#C9E44B"); txt(266, y4 + 41, "4 MIN", M.INTER_SB, 13, "#FF5A4A", "end")
txt(296, y4 + 32, "Imita los paneles LED de las estaciones (#0A0C0B, #C9E44B, #FF5A4A, #FFB84D, tipografía VT323).", M.INTER_R, 9.5, M.MARINO)
txt(296, y4 + 48, "Es el único sitio donde se salen de la paleta y de Bricolage/Inter.", M.INTER_R, 9.5, M.GRIS)

# ---------- entornos (themes.css): una cabecera de muestra por tema
y5 = y4 + 92
txt(58, y5, "Entornos", M.BRICOLAGE_XB, 18, M.MARINO)
txt(58, y5 + 18, 'Cada entorno se reconoce por su barra, además del favicon. Se activa con <html data-env="prod|dev|admin"> (brand-guide.md, 6).', M.INTER_R, 9.5, M.GRIS)
ENT = [("prod", "Producción", M.MARINO, M.NARANJA, M.MARINO, M.NARANJA, "#C4421F", "Identidad oficial, sin marcas"),
       ("dev", "Pruebas y web previa", M.MARINO, M.AMARILLO, M.AMARILLO, M.MARINO, "#C4421F", "Franja, etiqueta y línea amarillas"),
       ("admin", "Backoffice", M.NARANJA, M.MARINO, M.NARANJA, M.MARINO, M.MARINO, "Logo en marino: solo en este entorno")]
for j, (env, nom, barra, linea, f_bg, f_fg, boton, nota) in enumerate(ENT):
    ex, ey = 58 + j * 222, y5 + 34
    o.append(f'<rect x="{ex}" y="{ey}" width="208" height="84" fill="#FFFFFF" stroke="#EADFD3"/><rect x="{ex}" y="{ey}" width="208" height="38" fill="{barra}"/><rect x="{ex}" y="{ey + 38}" width="208" height="3" fill="{linea}"/>'
             f'<rect x="{ex + 10}" y="{ey + 9}" width="20" height="20" rx="4" fill="{f_bg}"/>' + M.silueta(ex + 14.6, ey + 12, 14, f_fg))
    txt(ex + 37, ey + 24, "ZaraMapa", M.BRICOLAGE_XB, 13, M.MARINO if env == "admin" else M.CREMA)
    if env == "dev":
        o.append(f'<rect x="{ex}" y="{ey}" width="208" height="3" fill="{M.AMARILLO}"/><rect x="{ex + 128}" y="{ey}" width="58" height="14" rx="3" fill="{M.AMARILLO}"/>')
        txt(ex + 157, ey + 10.5, "PRUEBAS", M.INTER_B, 8, M.MARINO, "middle")
    o.append(f'<rect x="{ex + 10}" y="{ey + 52}" width="60" height="20" rx="10" fill="{boton}"/>')
    txt(ex + 40, ey + 65.5, "Botón", M.INTER_SB, 9, "#FFFFFF", "middle"); txt(ex + 80, ey + 65.5, env, M.INTER_SB, 10, M.MARINO)
    txt(ex, ey + 100, nom, M.INTER_SB, 10.5, M.MARINO); txt(ex, ey + 114, nota, M.INTER_R, 8.5, M.GRIS)

svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "".join(x for x in o if x) + "</svg>"
(AQUI / "zaramapa-identidad.svg").write_text(svg, encoding="utf-8")
cairosvg.svg2png(bytestring=svg.encode(), write_to=str(AQUI / "zaramapa-identidad.png"), output_width=W * 2)
print("ok")
