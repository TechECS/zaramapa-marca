// Copia la marca en un repositorio consumidor según consumidores.json y anota la huella de cada copia en marca.lock.json.
// Uso: node sincronizar/sincronizar.mjs <repositorio> <carpeta del clon>
// Solo escribe archivos: el commit, el PR y la fusión son cosa de .github/workflows/sincronizar.yml.
import { existsSync, lstatSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve, sep } from "node:path";
import { pathToFileURL } from "node:url";
import { RAIZ, iconos, leer } from "./marca.mjs";

export const CONSUMIDORES = JSON.parse(leer("sincronizar/consumidores.json"));
export const LOCK = "marca.lock.json";
const huella = b => createHash("sha256").update(b).digest("hex");

/** Una copia nunca puede salir del clon ni tocar workflows, reglas de Claude o la configuración de git. */
export function destinoSeguro(ruta) {
  const partes = ruta.split("/");
  return ruta !== "" && !ruta.startsWith("/") && !ruta.includes("\\") && partes.every(p => p && p !== "." && p !== ".." && !p.startsWith(".")) && !/(^|\/)(CLAUDE\.md|package(-lock)?\.json|wrangler\.toml)$/i.test(ruta);
}

/** Módulo ES para los Workers, que no pueden leer archivos: tokens, temas y glifos como constantes. */
export function modulo() {
  const minimo = f => leer(f).replace(/\/\*[\s\S]*?\*\//g, "").replace(/\s*\n\s*/g, "").trim();
  return `// GENERADO desde TechECS/zaramapa-marca. No editar aquí: el cambio se hace en ese repositorio y llega solo.
export const TOKENS_CSS = ${JSON.stringify(minimo("brand/tokens.css"))};
export const TEMAS_CSS = ${JSON.stringify(minimo("brand/themes.css"))};
export const FAVICON_ADMIN = ${JSON.stringify(leer("brand/logo/favicon-admin.svg").trim())};
export const GLIFOS = ${JSON.stringify(iconos().G, null, 2)};
`;
}

/** { destino: Buffer } de todo lo que recibe un repositorio. */
export function copias(repo) {
  const c = CONSUMIDORES[repo];
  if (!c) throw new Error(`«${repo}» no está en consumidores.json`);
  const salida = {};
  for (const [origen, destino] of Object.entries(c.archivos)) {
    if (origen.endsWith("/")) {
      for (const e of readdirSync(join(RAIZ, origen), { recursive: true, withFileTypes: true })) {
        if (!e.isFile() || e.parentPath.includes("__pycache__")) continue;
        const f = join(e.parentPath, e.name);
        salida[destino + f.slice(join(RAIZ, origen).length).split(sep).join("/")] = readFileSync(f);
      }
    } else salida[destino] = readFileSync(join(RAIZ, origen));
  }
  if (c.modulo) salida[c.modulo] = Buffer.from(modulo());
  for (const d of Object.keys(salida)) if (!destinoSeguro(d)) throw new Error(`Destino no permitido: ${d}`);
  return salida;
}

function sinEnlaces(base, ruta) {
  let p = base;
  for (const parte of ruta.split("/")) {
    p = join(p, parte);
    if (existsSync(p) && lstatSync(p).isSymbolicLink()) throw new Error(`${ruta} pasa por un enlace simbólico`);
  }
  return p;
}

/** Escribe las copias y devuelve las rutas que gestiona la marca (incluidas las que retira). */
export function sincronizar(repo, carpeta) {
  const base = resolve(carpeta), nuevas = copias(repo), lock = join(base, LOCK);
  const antes = existsSync(lock) ? Object.keys(JSON.parse(readFileSync(lock, "utf8")).archivos) : [];
  const retiradas = antes.filter(f => !(f in nuevas) && destinoSeguro(f));
  for (const f of retiradas) rmSync(sinEnlaces(base, f), { force: true });
  for (const [f, datos] of Object.entries(nuevas)) {
    const p = sinEnlaces(base, f);
    mkdirSync(dirname(p), { recursive: true });
    writeFileSync(p, datos);
  }
  const archivos = Object.fromEntries(Object.keys(nuevas).sort().map(f => [f, huella(nuevas[f])]));
  writeFileSync(lock, JSON.stringify({ origen: "TechECS/zaramapa-marca", nota: "Copias sincronizadas: no se editan aquí.", archivos }, null, 2) + "\n");
  return [...Object.keys(archivos), ...retiradas, LOCK];
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [, , repo, carpeta] = process.argv;
  if (!repo || !carpeta) { console.error("Uso: node sincronizar/sincronizar.mjs <repositorio> <carpeta>"); process.exit(2); }
  console.log(sincronizar(repo, carpeta).join("\n"));
}
