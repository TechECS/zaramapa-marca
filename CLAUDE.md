# Reglas de zaramapa-marca

Para Claude y para cualquier persona que trabaje en el repositorio. Aquí vive la identidad visual de ZaraMapa y desde aquí llega a los demás repositorios. Un error aquí afecta a todos.

## Flujo
1. Rama desde `main` con prefijo `feat/`, `fix/`, `style/`, `docs/` o `chore/`. Una sola rama de marca a la vez.
2. Commits en Conventional Commits y en español: `tipo(ámbito): descripción`. El título del PR es el del commit principal.
3. PR contra `main`, fusionado con squash. Fusionar propaga el cambio a los demás repositorios, así que **no se fusiona sin que TechECS (GitHub `aabadmo4`) lo pida o lo confirme**, ni con una validación en rojo.
4. No se desactiva ni se salta una validación para que pase un cambio. Si la validación está mal, se corrige en su propio PR.
5. Todos los repositorios de ZaraMapa, también los nuevos, llevan `.github/workflows/borrar-ramas-fusionadas.yml`: al fusionar un PR borra su rama, salvo `main`, `master` y `develop`.

## Marca
- Normas: `brand/brand-guide.md`. Reutilizar antes que añadir. Un color nuevo entra primero en la guía (`herramientas/guia_identidad.py` y `brand/tokens.css`) con su función escrita.
- La web pública (`prod`) y las infografías y vídeos ya hechos conservan su aspecto (TechECS, 21-12-2026). Un cambio visible ahí se pregunta antes. En pruebas y backoffice hay más margen.
- Lo publicado no se regenera por una norma nueva.
- Las decisiones abiertas del README no se cambian sin preguntar.
- Lo que cambia por entorno va en `brand/themes.css` y solo con variables de `tokens.css`.

## Archivos generados
Se cambia la fuente y se regenera; no se editan a mano ni se elige una versión en un conflicto.

| Generado | Script |
|---|---|
| `brand/zaramapa-identidad.png/.svg` | `python herramientas/guia_identidad.py` |
| `brand/iconos/*.svg` | `python herramientas/iconos.py` (lee `brand/iconos.js`) |
| `brand/logo/*` | `python herramientas/logo.py` |
| `brand/youtube/*` | `python herramientas/youtube.py` (después de `iconos.py`) |
| `sincronizar/contrato.json` | `node sincronizar/contrato.mjs` |

## Antes de terminar
- `node --test sincronizar/*.test.mjs` sin errores.
- Si se añade un archivo que otro repositorio necesita, se apunta en `sincronizar/consumidores.json` y en la tabla de los workflows.
- Si cambia un tema: comprobar web de pruebas y backoffice a unos 412 px.
- Secretos, nunca en el repositorio. `MARCA_SYNC_TOKEN` solo se usa en los pasos que leen o escriben otros repositorios, nunca en los que ejecutan código de un PR.
