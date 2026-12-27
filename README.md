# ZaraMapa · Marca

La identidad visual de ZaraMapa: guía, colores, temas por entorno, tipografías, iconos y logo. Es el único sitio donde se cambia; el resto de repositorios recibe una copia de lo que usa.

| Qué | Dónde |
|---|---|
| Normas de uso | [`brand/brand-guide.md`](brand/brand-guide.md) |
| Guía visual | [`brand/zaramapa-identidad.png`](brand/zaramapa-identidad.png) |
| Colores y tipografías (variables CSS) | `brand/tokens.css` |
| Temas `prod`, `dev` y `admin` | `brand/themes.css` |
| Iconos | `brand/iconos.js` (fuente) y `brand/iconos/` (SVG sueltos, generados) |
| Logo y favicons | `brand/logo/` |
| Perfil, banner y marca de agua de YouTube | `brand/youtube/` |
| Fuentes web (OFL) | `brand/fonts/` |
| Identidad de las infografías en Python | `brand/infografias/` |
| Scripts que generan logo, iconos y guía | `herramientas/` |
| Reparto y validaciones | `sincronizar/` |

## Activar un entorno
Carga `tokens.css` y después `themes.css`, y pon el atributo en la raíz: `<html data-env="prod">`, `dev` o `admin`. Detalle y variables: [normas, apartado 6](brand/brand-guide.md#6-entornos-cada-uno-con-su-tema).

## Cómo llega un cambio a los demás repositorios
```
PR en este repo → validaciones → main → validaciones otra vez → PR en cada repo → develop (pruebas) → producción
```
1. **PR.** `comprobar.yml` valida la marca y la prueba en una copia de cada repositorio con sus propios tests. No sube nada.
2. **Fusión en `main`.** `sincronizar.yml` repite las validaciones. Si algo falla, no se propaga nada.
3. **Reparto.** Abre un PR en cada repositorio con los archivos que cambian. En ZaraMapa, zaramapa-servicios y zaramapa-app lo fusiona en `develop` (pruebas). En zaramapa-estado lo deja abierto, porque su `main` ya es producción.
4. **Producción.** Nunca es automática: cada repositorio sigue su flujo y necesita la confirmación de TechECS.

Qué se copia y a dónde: `sincronizar/consumidores.json`. Cada repositorio guarda la huella de sus copias en `marca.lock.json`, y su test de marca falla si alguien las edita allí.

### Qué se valida
| Validación | Evita |
|---|---|
| Paleta oficial, y los mismos valores en `tokens.css`, `iconos.js` y `marca.py` | Que un color cambie en un sitio y no en otro |
| Valores del tema `prod` fijados | Que cambie el aspecto de la web pública sin querer |
| Colores, letra y banda de infografías y vídeos fijados | Que las piezas nuevas se diferencien de las publicadas |
| Contraste AA en cada tema y en las combinaciones de la guía | Textos que no se leen |
| Los tres temas existen, están completos y se distinguen | Confundir pruebas o backoffice con producción |
| Contrato (`sincronizar/contrato.json`) | Quitar o renombrar una variable, un icono o un archivo que otro repositorio usa |
| SVG, CSS e `iconos.js` sin scripts, eventos, enlaces externos ni acceso a la red | Que un recurso de marca meta código en todas las webs |
| Destinos de copia limitados y sin enlaces simbólicos | Que la sincronización toque workflows, configuración o archivos fuera del repositorio |
| SVG generados al día | Un logo o una guía que no salen de sus scripts |
| Tests de cada repositorio con la marca nueva | Romper una web al propagar |

Las acciones de GitHub van fijadas a un commit, los workflows solo tienen permiso de lectura y el token de sincronización no llega a los scripts que ejecuta un PR.

**Rama protegida:** `main` solo cambia con un PR y con las validaciones en verde («validar» y una por repositorio), también para quien administra. Sin pushes directos ni forzados. Se repiten después de fusionar y antes de propagar.

## Puesta en marcha
Hace falta un secreto en este repositorio (Settings → Secrets and variables → Actions), `MARCA_SYNC_TOKEN`: un token de grano fino de GitHub con propietario TechECS, solo para `ZaraMapa`, `zaramapa-servicios`, `zaramapa-app` y `zaramapa-estado`, con **Contents** y **Pull requests** en lectura y escritura. Caduca como máximo al año: apunta la fecha. Sin él las validaciones de «consumidores» fallan y no se propaga nada.

## En local
```sh
node --test sincronizar/*.test.mjs                          # validaciones
node sincronizar/probar.mjs ZaraMapa ../ZaraMapa            # aplica la marca en un clon y pasa sus tests
node sincronizar/contrato.mjs                               # actualiza el contrato al añadir o quitar algo
pip install -r herramientas/requirements.txt
python herramientas/logo.py && python herramientas/iconos.py && python herramientas/youtube.py && python herramientas/guia_identidad.py
```

## Pendiente: decisiones abiertas de la identidad de marca
**Estado: propuesta de unificación documentada en `brand/brand-guide.md` (apartado 9), pendiente de decisión.**

La guía recoge los colores de apoyo que ya usaban la web, las capas, las infografías y los vídeos. Quedan dos que se documentaron en lugar de corregirse; la propuesta del apartado 9 de las normas los resuelve junto con otras dos parejas casi iguales, con el detalle de a qué afecta cada cambio:

- **Dos naranjas oscuros casi iguales:** `#C4421F` (web: botones y fondos con texto blanco, `--brand-d`, `iconos.js`) y `#B8431F` (infografías: texto naranja sobre crema, `infografias/marca.py`). Propuesta: quedarse con `#C4421F`, que cumple AA con texto blanco y sobre crema.
- **Amarillo oscuro `#D99A3A`:** borde de la capa Inundable T100. Propuesta: retirarlo y usar naranja `#E05A36`.
- **Además (propuesta):** azul río `#3B7EA1` en lugar del cielo oscuro `#4C9CC0`, y línea `#EADFD3` en lugar de la arena `#F3ECE3`.

Resuelto el 21-12-2026: el verde `#3F9C6D` y el violeta `#6C5B9E` de «Servicios de proximidad» no eran colores de la guía y se han sustituido por colores de la guía e iconos de `iconos.js` (normas, plantilla 2.1).
