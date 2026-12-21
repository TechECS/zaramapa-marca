// Aplica la marca en un clon y ejecuta las comprobaciones de ese repositorio (consumidores.json, «comprobar»).
// Uso: node sincronizar/probar.mjs <repositorio> <carpeta del clon>
// En Actions no se muestra la salida de esas comprobaciones: los registros de un repositorio público los ve cualquiera
// y la de los repositorios privados incluye contenidos sin publicar. Para ver el detalle, ejecútalo en local.
import { spawnSync } from "node:child_process";
import { CONSUMIDORES, sincronizar } from "./sincronizar.mjs";

const [, , repo, carpeta] = process.argv;
const oculto = process.env.GITHUB_ACTIONS === "true";
sincronizar(repo, carpeta);
for (const [i, orden] of CONSUMIDORES[repo].comprobar.entries()) {
  const r = spawnSync(orden, { cwd: carpeta, shell: true, stdio: oculto ? "ignore" : "inherit" });
  console.log(`${r.status === 0 ? "Correcta" : "FALLA"}: comprobación ${i + 1} (${orden})`);
  if (r.status !== 0) {
    if (oculto) console.log(`::error::${repo} no pasa «${orden}» con esta marca. Detalle, en local: node sincronizar/probar.mjs ${repo} ../${repo}`);
    process.exit(1);
  }
}
