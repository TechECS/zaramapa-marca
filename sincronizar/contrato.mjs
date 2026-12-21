// Contrato: lo que los demás repositorios pueden estar usando (variables, glifos, emojis y archivos de brand/).
// Añadir es libre. Quitar o renombrar algo hace fallar las validaciones hasta actualizar contrato.json a propósito:
//   node sincronizar/contrato.mjs   (el cambio se ve en el PR; antes, comprobar que ningún repositorio lo usa)
import { existsSync, readdirSync, writeFileSync } from "node:fs";
import { join, relative } from "node:path";
import { pathToFileURL } from "node:url";
import { RAIZ, iconos, leer, temas, variables } from "./marca.mjs";

export function actual() {
  const z = iconos();
  return {
    variables: Object.keys({ ...variables(leer("brand/tokens.css")), ...temas(leer("brand/themes.css")).prod }).sort(),
    glifos: Object.keys(z.G).sort(),
    emojis: Object.keys(z.MAPA).sort(),
    funciones: Object.keys(z).sort(),
    archivos: readdirSync(join(RAIZ, "brand"), { recursive: true, withFileTypes: true })
      .filter(e => e.isFile() && !e.parentPath.includes("__pycache__")).map(e => relative(RAIZ, join(e.parentPath, e.name))).sort(),
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const f = join(RAIZ, "sincronizar/contrato.json"), nuevo = !existsSync(f);
  writeFileSync(f, JSON.stringify(actual(), null, 1) + "\n");
  console.log(nuevo ? "contrato.json creado" : "contrato.json actualizado");
}
