# Guía de marca de ZaraMapa: normas de uso

Complementan la guía visual (`brand/zaramapa-identidad.png`, generada con `herramientas/guia_identidad.py`). La guía dice **qué** recursos hay; estas normas dicen **cuándo** usar cada uno y **por qué**. Valen para todo lo que sale de ZaraMapa: web, mapa, infografías, vídeos, redes, monitor de estado (zaramapa-estado) y backoffice (zaramapa-servicios).

**Dónde vive la marca.** Este repositorio, `TechECS/zaramapa-marca`, es el único sitio donde se cambia. Los demás reciben una copia de lo que necesitan (`sincronizar/consumidores.json`) y no la editan: su test de marca falla si alguien la toca. Las rutas de estas normas son de este repositorio.

| Repositorio | Qué hace | Qué recibe |
|---|---|---|
| ZaraMapa | Web, mapa, infografías y vídeos | Tokens, temas, iconos, fuentes, favicons, logos y `marca.py` |
| zaramapa-servicios | Backoffice (admin.zaramapa.es) y bot de Telegram | Un módulo con tokens, temas y glifos. La página Marca lee la guía de la rama `main` de aquí |
| zaramapa-estado | Monitor de estado público | Tokens, temas, iconos, logo y favicon |
| zaramapa-app | App para Android | Tokens, iconos, fuentes, logo y símbolo. Con ellos genera sus colores, los marcadores del mapa y los iconos de la app |
| zaramapa-voces | Generador de voces en Colab | Nada: **exento** (decisión de TechECS, 21-12-2026). Es una herramienta interna y lo que produce es audio. Su panel de Colab y sus mensajes pueden usar otros colores y emojis. Si algún día genera algo visual que se publique, ese resultado sí sigue estas normas |

## 1. Principio: reutilizar antes que añadir

1. Antes de crear un color, un icono, una escala o un estilo, busca uno que ya cumpla la misma función en la guía, en `brand/tokens.css`, en `brand/iconos.js` o en `brand/infografias/marca.py`.
2. Si no existe, adapta el uso (otro tono de la guía, un patrón, un grosor, una etiqueta) antes que añadir algo nuevo.
3. Solo si nada de lo anterior sirve, se añade, y siempre **primero a la guía** (`guia_identidad.py` y `tokens.css`), con su función escrita, en un PR de este repositorio. Nunca se añade un color dentro del PR de una capa, una infografía o una página.
4. Una pieza ya publicada (infografía, vídeo, voz) **no se regenera** para aplicar una norma nueva. Las normas valen para lo que se haga a partir de ahora; lo anterior se corrige solo si hay que regenerarlo por otro motivo.
5. **Las infografías y los vídeos nuevos se generan con los recursos de este repositorio y mantienen el aspecto de los ya publicados** (TechECS, 21-12-2026). Las infografías usan `infografias/marca.py`; los vídeos, `tokens.css`, `fonts/` y `logo/`. ZaraMapa los recibe sincronizados. Sus colores, letra y banda de marca están fijados en las validaciones: cambiarlos necesita confirmación.
6. Los cambios de marca se hacen desde una sola rama a la vez (`CLAUDE.md`) y las decisiones abiertas del README no se cambian sin preguntar.

## 2. Colores: función de cada uno

| Color | Función | Cuándo | Cuándo no |
|---|---|---|---|
| Naranja `#E05A36` | Marca y acento: lo que tiene que verse primero | Símbolo del logo, barra superior de infografías, un dato destacado, iconos de tráfico, vehículo propio e incidencias (apartado 5) | Texto pequeño sobre crema o blanco, o fondo de texto blanco pequeño: no llega al contraste AA. Usa el naranja oscuro |
| Naranja oscuro `#C4421F` | Naranja con contraste AA | Botones y chips con texto blanco, enlaces y texto naranja sobre crema o blanco | Como color de marca en grande (logo, barras): ahí va `#E05A36` |
| Marino `#1D233D` | Texto, fondos oscuros y lo «normal» o disponible | Texto, cabeceras, pie, iconos de transporte público y movilidad, estado «abierto o disponible» | Avisos o errores |
| Amarillo `#F7C06D` | Atención y «por confirmar» | Avisos, contingencia, estado «por confirmar», etiqueta de especiales («Lo que no cabía»), entorno de pruebas, iconos de las capas de Explorar (apartado 5) | Errores o caídas (eso es naranja); texto amarillo sobre crema (no se lee) |
| Crema `#FCF7F2` | Fondo de todo | Fondo de web, infografías y paneles | Texto |
| Azul cielo `#8ECAE6` | Información, agua, clima y «todo bien» en estados técnicos | Iconos de servicios, salud, clima y agua (apartado 5), capas de agua y clima, estado «normal» o «funciona» del monitor y del backoffice | Texto (bajo contraste); como «abierto» en el mapa (eso es marino) |
| Blanco `#FFFFFF` | Solo texto o icono sobre fondo oscuro o naranja oscuro, y superficies de tarjetas sobre crema | | Fondo general (es crema) |

Los colores de apoyo de la guía (granate `#8E2F12`, cielo oscuro `#4C9CC0`, azul río `#3B7EA1`, gris texto `#5B6270`, gris `#8A90A0`, arena `#F3ECE3`, línea `#EADFD3`) se usan solo para la función que tienen escrita en la guía y como categorías adicionales de una capa o un gráfico (plantilla 2.1).
Las transparencias del marino (`rgba(29,35,61,…)`) para líneas, sombras y fondos suaves no cuentan como color nuevo.

### 2.1 Capas y gráficos con categorías (plantilla)

Una capa o un gráfico con varias categorías (tipos de servicio, épocas, estados) se colorea así, en este orden:

1. **Paleta principal**: naranja `#E05A36`, amarillo `#F7C06D`, azul cielo `#8ECAE6` y marino `#1D233D`. La crema es el fondo y no se usa como categoría.
2. **Colores de apoyo**, si hacen falta más: granate `#8E2F12`, cielo oscuro `#4C9CC0`, azul río `#3B7EA1`, gris texto `#5B6270`. El gris `#8A90A0` queda para «inactivo, cerrado o desaparecido».
3. **Icono además del color**: cada categoría lleva su glifo de `iconos.js` en el marcador o en la ventana. Así se distinguen aunque dos colores se parezcan o la persona no distinga bien los colores.
4. Si con todo eso no basta, se agrupan categorías o se separa la capa en dos. **Nunca se añade un color fuera de la guía** (norma 1.3).
5. Dos categorías que salen juntas en el mapa no llevan tonos de la misma familia que cuesten distinguir (por ejemplo, naranja `#E05A36` y naranja oscuro `#C4421F`).

Ejemplo de referencia, «Servicios de proximidad» (`content/capas/2027-07-servicios-proximidad.js`):

| Categoría | Color | Icono |
|---|---|---|
| Centro de salud | Naranja `#E05A36` | `health` |
| Colegio | Amarillo `#F7C06D` | `school` |
| Farmacia | Azul cielo `#8ECAE6` | `pharmacy` |
| Alimentación o mercado | Naranja texto `#B8431F` (pasará a granate `#8E2F12` con la propuesta del apartado 9) | `cart` |
| Parada de transporte público | Marino `#1D233D` | `bus` |
| Biblioteca pública | Gris texto `#5B6270` | `book` |
| Deporte municipal | Cielo oscuro `#4C9CC0` | `sport` |

La «Ciudad de los 15 minutos» usa los mismos iconos para cada servicio y añade `tree` para los parques.

## 3. Combinaciones permitidas (texto sobre fondo)

| Fondo | Texto o icono | Ejemplo |
|---|---|---|
| Crema o blanco | Marino; naranja oscuro para énfasis o enlaces | Cuerpo de texto, enlaces |
| Marino | Crema o blanco; naranja o amarillo para acentos | Cabeceras, pie, banda de marca |
| Naranja `#E05A36` | Blanco solo en texto grande (≥ 18,5 px en negrita) o icono; crema en el logo. Marino en el logo **solo en el backoffice** (excepción, apartado 6) | Logo sobre naranja, iconos de marcador |
| Naranja oscuro `#C4421F` | Blanco | Botones, chips activos |
| Amarillo | Marino | Avisos, badges de entorno, etiqueta de especiales |
| Azul cielo | Marino | Estados «normal», iconos de farmacia |

`ZMIcons.fgDe()` ya decide blanco o marino según el fondo. No combines naranja con amarillo como texto y fondo, ni azul cielo con blanco.

## 4. Estados: dos escalas distintas

Hay dos tipos de estado y cada uno tiene su escala. No se mezclan.

| Escala | Para qué | Bien | Atención | Mal | Sin datos |
|---|---|---|---|---|---|
| **Disponibilidad** (mapa) | ¿Está abierto o funciona el servicio para el ciudadano? | Marino «abierto o disponible» | Amarillo «por confirmar» | Gris `#8A90A0` «cerrado o sin servicio» | Gris |
| **Salud técnica** (monitor y backoffice) | ¿Funciona nuestra web o un proceso? | Azul cielo «normal» | Amarillo «contingencia, aviso» | Naranja «caída, error, bloqueo» | Marino al 14 % |

**Excepción del monitor de estado** (TechECS, 22-12-2026): el panel público usa solo marino y blanco, y lo normal va en blanco. El color queda para lo que necesita atención: amarillo en contingencia o aviso, naranja en caída, error o bloqueo. El backoffice sigue con la escala de la tabla.

Los fondos suaves de la guía (`#E4F2F9` bien, `#FDEBCB` atención, `#FADAD0` mal) son la versión clara de la escala de salud, para cajas de aviso. El estado nunca se da solo con color: lleva texto o icono.

## 5. Iconos y su color

- Solo los glifos de `brand/iconos.js`, con `emojiIcon()` o `ZMIcons` (en los Workers, el módulo `GLIFOS` sincronizado). No se redibujan ni se copian a mano. Excepción única: el panel LED de Cercanías.
- El color de fondo de cada icono de capa está en `E` de `iconos.js` y es el de su **familia**. Hay cuatro, una por color de la paleta principal, y nada más (decisión de TechECS, 21-12-2026):

| Fondo | Familia | Iconos |
|---|---|---|
| Naranja `#E05A36` | Tráfico, vehículo propio e incidencias: lo que pasa en la calzada | fuel, plug, parking, truck, camera, warn, stop, barrier (Obra), flame, walk |
| Marino `#1D233D` | Transporte público y movilidad | bus, tram, train, station, rail, card, bike, bikepark, moto, taxi |
| Azul cielo `#8ECAE6` | Servicios, salud, clima y agua | pharmacy, health, school, cart, sport, book, tree, antenna, storm, thermo, air, wave, snow (refugio climático) |
| Amarillo `#F7C06D` | Explorar: lugares, territorio, historia, patrimonio y culto | pin, compass, sinkhole, wall, bank, chart, village, flag, tower (torre o torreón), gate (puerta), church (iglesia), mosque (mezquita), synagogue (sinagoga), temple (templo de otras religiones) |

- Culto: cada edificio religioso lleva el icono de su religión (iglesia, mezquita, sinagoga o templo). `flag` (Hito) es solo para mojones y puntos de referencia, nunca para iglesias ni conventos.

- El glifo va en blanco sobre naranja y marino, y en marino sobre azul cielo y amarillo (`ZMIcons.fgDe()` lo decide).
- Iconos «semánticos» (`sem` en `E`): truck, warn, stop, barrier, los de servicios de proximidad, los de patrimonio y culto y snow. En el mapa toman el color que les da la capa (estado, tipo de incidencia o categoría, plantilla 2.1); el de la familia es el de la guía y el de las listas.
- Los iconos de interfaz (bell, info, calendar, bolt, target, phone, play, check, close, arrow, map, layers, image) no tienen familia: van en trazo del color del texto o en marino.
- Un icono nuevo toma el fondo de su familia. Si no encaja en ninguna, se decide primero aquí.
- `barrier` se llama **Obra** y es también el icono de obraseincidenciaszaragoza.es.
- En la interfaz (botones, menús, backoffice) los iconos van en trazo, del color del texto, sin fondo de color.

## 6. Entornos: cada uno con su tema

Para no confundir dónde estás, cada entorno tiene un favicon y un tema. El logo, la paleta y las tipografías son los mismos.

| Entorno | Dirección | `data-env` | Favicon | Barra superior | Acento | Botón principal | Barra del navegador |
|---|---|---|---|---|---|---|---|
| Web de producción | www.zaramapa.es (y su espejo de Netlify) | `prod` | Marino con símbolo naranja (`favicon.svg`) | Marino | Naranja | Naranja oscuro | Marino |
| Web de pruebas | zgz.techecs.eu (y su espejo) | `dev` | Amarillo con símbolo marino (`favicon-pruebas.svg`) | Marino, con franja y etiqueta «Pruebas» amarillas | Amarillo | Naranja oscuro | Amarillo |
| Web previa | previa.mapa-zaragoza.pages.dev (con Access) | `dev` | Amarillo, como pruebas | Como pruebas | Amarillo | Naranja oscuro | Amarillo |
| Backoffice | admin.zaramapa.es | `admin` | Naranja con símbolo marino (`favicon-admin.svg`) | Naranja, con el logo en marino como el favicon | Marino | Marino | Naranja |
| Monitor de estado | techecs.github.io/zaramapa-estado | `prod` | Marino (como producción) | Fondo marino en todo el panel, logo en blanco | Ninguno: color solo en avisos y fallos | No tiene | Marino |

El espejo de pruebas lleva además la etiqueta «Espejo de contingencia · pruebas». La web previa incluye borradores y programados: solo para revisar. El backoffice conserva la etiqueta amarilla «Producción» en la cabecera.

**Excepción del backoffice** (TechECS, 21-12-2026): el logo en marino sobre naranja se usa solo en `admin`, para ver a simple vista que estás en administración. Contraste 4,2:1: vale para el logo y texto grande, no para texto pequeño. En lo público, el logo sobre naranja sigue en crema (`zaramapa-icono-naranja`).

### Cómo activar un entorno

1. Carga los dos archivos, en este orden: `tokens.css` (valores fijos) y `themes.css` (lo que cambia por entorno).
2. Pon el atributo en la raíz: `<html lang="es" data-env="prod">`, `data-env="dev"` o `data-env="admin"`. Sin atributo se aplica `prod`.
3. En el CSS de la página usa las variables, no el color: `background: var(--zm-env-barra)`.

| Variable | Para qué |
|---|---|
| `--zm-env-barra`, `--zm-env-barra-texto` | Fondo y texto de la barra superior. En `admin`, el texto en marino solo grande (desde 18,5 px en negrita) |
| `--zm-env-control`, `--zm-env-control-texto` | Botones y etiquetas pequeñas dentro de la barra |
| `--zm-env-acento` | Línea de la barra y filetes. Nunca texto: el amarillo y el azul cielo no se leen sobre crema |
| `--zm-env-accion`, `--zm-env-accion-texto` | Botón principal |

La franja y la etiqueta de `dev` las pinta `themes.css` sola, sin HTML. No reciben clics ni mueven nada de la página, y no salen al imprimir.

En ZaraMapa, `scripts/build-blog.mjs` pone `data-env`, el favicon y la barra del navegador según `ENTORNO` (`ENTORNO=pruebas` → `dev`); en local y en producción queda `prod`.

## 7. Conflictos detectados (diciembre de 2026)

Las rutas de esta tabla son del repositorio ZaraMapa salvo `iconos.js`. Ninguno se corrige regenerando piezas ya publicadas (norma 1.4). La 1 y la 3 forman parte de la propuesta del apartado 9, pendiente de decisión.

| # | Conflicto | Dónde | Propuesta |
|---|---|---|---|
| 1 | Dos naranjas oscuros casi iguales: `#C4421F` y `#B8431F` | web e `iconos.js` / `scripts/infografias/marca.py` | Decisión abierta: apartado 9 |
| 2 | Verde `#3F9C6D` y violeta `#6C5B9E`, y emojis en las ventanas | Capas «Servicios de proximidad» y «Ciudad de los 15 minutos» | Corregido (diciembre de 2026): no eran colores de la guía. Farmacia pasa a azul cielo y biblioteca a gris texto; los emojis, a iconos de la guía (`health`, `school`, `cart`, `tree`, `sport`). Se retira la excepción «verde y violeta en mapas de más de 5 categorías»: rige la plantilla 2.1. La infografía y el vídeo de julio no usaban esos colores y no cambian |
| 3 | Amarillo oscuro `#D99A3A` | Borde de Inundable T100 | Decisión abierta: apartado 9 |
| 4 | Grises de Tailwind (`#374151`, `#4B5563`, `#6B7280`) y grises del pie (`#C9D1DA`, `#8D99A6`, `#36424F`) | `public/assets/site.css` | Sustituir por gris texto `#5B6270`, gris `#8A90A0` o crema con transparencia la próxima vez que se toque el CSS. No cambia ninguna pieza publicada |
| 5 | Fondos suaves fuera de la guía (`#FDEBE4`, `#FDF1EA`) y marrón `#8A5A00` | `site.css` y `public/index.html` | Usar los fondos suaves de la guía (`#FADAD0`, `#FDEBCB`) y marino para el texto |
| 6 | `#E3D9CA` como primer tramo de la escala de tráfico | `content/capas/2027-03-intensidad-trafico.js` | Debería ser el primero de la secuencial cálida (`#FCE9BC`). La infografía y los vídeos de marzo ya están hechos con él: se deja así y se usa la escala de la guía en las próximas |
| 7 | Bordes `#C9BFB3` y `#E8DFD3` | `public/index.html` | Usar línea `#EADFD3` |
| 9 | Iconos con colores que no seguían su familia (cámara en marino, taxi en amarillo, incendio y atropello en naranja oscuro, lugar en naranja, capas de Explorar en marino) | `iconos.js` | Corregido (21-12-2026): un color por familia (apartado 5). Cambia el color de esos marcadores en el mapa; las infografías y los vídeos publicados no se regeneran |
| 8 | Blanco sobre naranja `#E05A36` en botones y etiquetas pequeñas | backoffice (zaramapa-servicios) | Corregido: el backoffice usa naranja oscuro `#C4421F` para botones y chips con texto blanco |

## 8. Antes de dar por buena una pieza

- ¿Usa solo colores de la guía y cada uno para su función?
- ¿El texto cumple AA (combinaciones de la tabla 3)?
- ¿El estado se entiende sin color (texto o icono)?
- ¿Los iconos son de `iconos.js` y con el fondo de su familia?
- ¿Se ve en qué entorno estás (`data-env`, favicon y barra del navegador)?

## 9. Propuesta abierta: unificar los colores de apoyo

**Estado:** propuesta, pendiente de decisión de TechECS (21-12-2026). No se aplica hasta que se apruebe. Mientras tanto, lo nuevo usa el tono que la propuesta conserva.

Hoy la guía tiene 10 colores de apoyo y tres parejas que casi no se distinguen a simple vista. La propuesta deja 6: granate, azul río, gris texto, gris, línea y naranja oscuro.

| Cambio | Hoy | Quedaría | Por qué |
|---|---|---|---|
| Naranjas oscuros | `#C4421F` (web) y `#B8431F` (infografías) | `#C4421F` | Cumple AA con texto blanco (5,1:1) y sobre crema (4,8:1). Uno solo basta para las dos funciones |
| Azules oscuros | Cielo oscuro `#4C9CC0` y azul río `#3B7EA1` | `#3B7EA1` | El cielo oscuro no llega a AA ni como borde sobre crema (2,9:1); el azul río sí se lee (4,2:1) |
| Beiges | Arena `#F3ECE3` y línea `#EADFD3` | `#EADFD3` | Casi iguales; uno vale para chips y separadores |
| Amarillo oscuro | `#D99A3A` | Se retira | Solo lo usa un borde. Inundable T100 pasa a borde naranja `#E05A36` (familia de riesgo) |

### A qué afecta

| Cambio | Web y mapa | Capas | Infografías y vídeos | Guía y logo |
|---|---|---|---|---|
| Naranjas | Nada (ya usa `#C4421F`) | «Servicios de proximidad» (alimentación), «Arte en la calle» (siglo XXI) y «Murales y Festival Asalto» (festival): al estar junto al naranja, mejor granate `#8E2F12` | `NARANJA_OSCURO` de `infografias/marca.py` y `scripts/tiktok/escena.html`. Las 9 SVG de `public/assets/infografias/` llevan `#B8431F` | Lema del logo vertical sobre claro (`herramientas/logo.py`) |
| Azules | Borde de Inundable T500 y círculo de «mi ubicación» (`public/assets/mapa/main.js`) | Primer tramo de «Ciudad de los 15 minutos» y deporte en «Servicios de proximidad» | `quince-minutos.py`, `calor.py` y el guion del vídeo de julio | Guía |
| Beiges | `--chip` de `public/assets/site.css` y `public/index.html` | Ninguna | Ninguna | Guía |
| Amarillo oscuro | Borde de Inundable T100 | Ninguna | Ninguna | Guía |

No afecta a zaramapa-servicios (backoffice y bot): de estos colores solo recibe los tokens.

### Cómo se aplicaría

1. Un PR en este repositorio (norma 1.3) que cambia `tokens.css`, `guia_identidad.py`, `infografias/marca.py`, `iconos.js` si hiciera falta y este documento.
2. Un PR en ZaraMapa con la web y las capas (cambios de una línea).
3. Las infografías y los vídeos ya publicados **no se regeneran** (norma 1.4): pasan al tono nuevo cuando se regeneren por otro motivo. El logo vertical se regenera con `python herramientas/logo.py`.
4. Riesgo: bajo. Los cambios de tono son de unos pocos puntos de luminosidad y no cambian el aspecto de la marca.

