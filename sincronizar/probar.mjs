// Aplica la marca en un clon y ejecuta las comprobaciones de ese repositorio (consumidores.json, «comprobar»).
// Uso: node sincronizar/probar.mjs <repositorio> <carpeta del clon>
import { execSync } from "node:child_process";
import { CONSUMIDORES, sincronizar } from "./sincronizar.mjs";

const [, , repo, carpeta] = process.argv;
sincronizar(repo, carpeta);
for (const orden of CONSUMIDORES[repo].comprobar) {
  console.log(`\n$ ${orden}`);
  execSync(orden, { cwd: carpeta, stdio: "inherit" });
}
