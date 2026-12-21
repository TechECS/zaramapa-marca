"""Exporta la biblioteca de iconos de ZaraMapa (brand/iconos.js) como SVG sueltos en brand/iconos/.
Uso (desde la raíz del proyecto):  python herramientas/iconos.py   (necesita node)"""
import json, subprocess
from pathlib import Path
BRAND = Path(__file__).parents[1] / "brand"; AQUI = BRAND / "iconos"

def cargar():
    js = f"global.window={{}};require('vm').runInThisContext(require('fs').readFileSync('{BRAND}/iconos.js','utf8'));const z=window.ZMIcons;console.log(JSON.stringify({{G:z.G,E:z.E,M:z.MAPA}}))"
    return json.loads(subprocess.check_output(["node", "-e", js]))

NOMBRES = {"fuel": "Gasolinera", "plug": "Recarga", "truck": "Carga/descarga", "camera": "Cámara DGT", "bus": "Autobús", "tram": "Tranvía", "train": "Cercanías", "station": "Estación", "card": "Tarjeta bus",
           "bike": "Bicicleta", "moto": "Moto", "taxi": "Taxi", "parking": "Zona ORA", "pharmacy": "Farmacia", "antenna": "Antena", "warn": "Incidencia",
           "stop": "Corte", "wave": "Zona inundable", "rail": "Ferrocarril", "walk": "Atropello", "barrier": "Obra", "storm": "Alerta AEMET", "thermo": "Estación AEMET", "air": "Calidad del aire", "flame": "Incendio", "pin": "Lugar",
           "bikepark": "Aparcabicis", "sinkhole": "Dolina", "village": "Barrio rural", "flag": "Hito", "wall": "Muralla", "compass": "Menú / Término municipal", "bell": "Alertas", "book": "Datos y fuentes", "info": "Información", "calendar": "Fecha", "bolt": "Aviso inmediato", "target": "Filtro", "phone": "Telegram", "bank": "Fuente oficial", "play": "Vídeo", "check": "Correcto", "close": "Cerrar", "chart": "Infografía", "arrow": "Cómo llegar",
           "layers": "Capas", "map": "Mapa", "image": "Satélite",
           "tower": "Torre o torreón", "gate": "Puerta", "church": "Iglesia", "mosque": "Mezquita", "synagogue": "Sinagoga", "temple": "Templo (otras)", "snow": "Refugio climático",
           "health": "Centro de salud", "school": "Colegio", "cart": "Alimentación", "tree": "Parque", "sport": "Deporte"}

if __name__ == "__main__":
    d = cargar(); n = 0
    for k, g in d["G"].items():
        bg = d["E"].get(k, {}).get("bg", "#1D233D"); fg = "#1D233D" if bg in ("#F7C06D", "#8ECAE6") else "#FFFFFF"
        (AQUI / f"{k}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48"><circle cx="24" cy="24" r="23" fill="{bg}"/>'
            f'<g transform="translate(10 10) scale(1.1667)" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{g}</g></svg>', encoding="utf-8"); n += 1
    print(n, "iconos exportados")
