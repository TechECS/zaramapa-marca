// Lectura de los recursos de marca, compartida por la sincronización y las validaciones. Sin dependencias.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

export const RAIZ = join(dirname(fileURLToPath(import.meta.url)), "..");
export const leer = f => readFileSync(join(RAIZ, f), "utf8");
export const sinComentarios = css => css.replace(/\/\*[\s\S]*?\*\//g, "");

/** Variables --zm-* que declara un CSS: { nombre: valor }. */
export function variables(css) {
  return Object.fromEntries([...sinComentarios(css).matchAll(/(--zm-[\w-]+)\s*:\s*([^;}]+)/g)].map(m => [m[1], m[2].trim()]));
}

/** Variables de cada tema, con las de producción como base: { prod, dev, admin }. */
export function temas(css) {
  const bloques = [...sinComentarios(css).matchAll(/([^{}]+)\{([^{}]*)\}/g)].map(m => [m[1].trim(), variables(m[2])]);
  const de = env => Object.assign({}, ...bloques.filter(([sel]) => sel.split(",").some(s => s.trim() === `[data-env="${env}"]`)).map(([, v]) => v));
  const prod = de("prod");
  return { prod, dev: { ...prod, ...de("dev") }, admin: { ...prod, ...de("admin") } };
}

/** window.ZMIcons de brand/iconos.js. */
export function iconos(js = leer("brand/iconos.js")) {
  const window = {};
  vm.runInNewContext(js, { window }, { timeout: 1000 });
  return window.ZMIcons;
}

export function contraste(a, b) {
  const lum = hex => {
    const n = parseInt(hex.slice(1), 16);
    const [r, g, z] = [n >> 16, (n >> 8) & 255, n & 255].map(v => ((v /= 255) <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
    return 0.2126 * r + 0.7152 * g + 0.0722 * z;
  };
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
}
