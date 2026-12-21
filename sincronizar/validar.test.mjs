// Validaciones de la marca. Se ejecutan en cada PR y otra vez antes de propagar un cambio a los demás repositorios.
import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, readdirSync, rmSync, statSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, relative } from "node:path";
import { RAIZ, contraste, iconos, leer, sinComentarios, temas, variables } from "./marca.mjs";
import { actual } from "./contrato.mjs";
import { CONSUMIDORES, LOCK, copias, destinoSeguro, sincronizar } from "./sincronizar.mjs";

const T = variables(leer("brand/tokens.css")), TEMAS = temas(leer("brand/themes.css")), Z = iconos();
const valor = v => { const m = /^var\((--zm-[\w-]+)\)$/.exec(v); return m ? T[m[1]] : v; };
const color = n => T[`--zm-${n}`].toUpperCase();
const PRINCIPAL = ["naranja", "marino", "amarillo", "crema", "cielo"].map(color);
const COLORES = new Set(Object.values(T).filter(v => v.startsWith("#")).map(v => v.toUpperCase()));
const archivos = ext => readdirSync(join(RAIZ, "brand"), { recursive: true, withFileTypes: true }).filter(e => e.isFile() && ext.test(e.name)).map(e => relative(RAIZ, join(e.parentPath, e.name)));

test("paleta principal: los cinco colores oficiales", () => {
  assert.deepEqual(PRINCIPAL, ["#E05A36", "#1D233D", "#F7C06D", "#FCF7F2", "#8ECAE6"]);
});

test("iconos.js y marca.py usan los mismos colores que tokens.css", () => {
  for (const [nombre, hex] of Object.entries(Z.colores)) assert.ok(COLORES.has(hex.toUpperCase()), `iconos.js: ${nombre} ${hex}`);
  const py = Object.fromEntries([...leer("brand/infografias/marca.py").matchAll(/^([A-Z_, ]+) = ((?:"#[0-9A-F]{6}"(?:, )?)+)/gim)].flatMap(m => m[1].split(", ").map((n, i) => [n, m[2].match(/#[0-9A-F]{6}/gi)[i]])));
  assert.ok(Object.keys(py).length >= 7, "no se ha podido leer la paleta de marca.py");
  for (const [nombre, hex] of Object.entries(py)) assert.ok(COLORES.has(hex.toUpperCase()), `marca.py: ${nombre} ${hex}`);
  for (const n of ["NARANJA", "MARINO", "AMARILLO", "CREMA", "CIELO"]) assert.equal(py[n].toUpperCase(), Z.colores[n].toUpperCase(), n);
});

test("el fondo de cada icono es de la paleta principal", () => {
  for (const [k, { bg }] of Object.entries(Z.E)) { assert.ok(PRINCIPAL.includes(bg.toUpperCase()), `${k}: ${bg}`); assert.ok(Z.G[k], `${k} no tiene glifo`); }
  for (const [emoji, k] of Object.entries(Z.MAPA)) assert.ok(Z.G[k] && Z.E[k], `${emoji} apunta a «${k}», que no existe`);
});

test("temas: existen los tres, completos, distintos y solo con tokens", () => {
  const claves = Object.keys(TEMAS.prod);
  assert.ok(claves.length >= 5);
  for (const [env, tema] of Object.entries(TEMAS)) {
    assert.deepEqual(Object.keys(tema), claves, env);
    for (const [k, v] of Object.entries(tema)) assert.ok(valor(v)?.startsWith("#"), `${env} ${k}: ${v} no es un token de color`);
  }
  const aspecto = env => JSON.stringify([valor(TEMAS[env]["--zm-env-barra"]), valor(TEMAS[env]["--zm-env-acento"])]);
  assert.equal(new Set(["prod", "dev", "admin"].map(aspecto)).size, 3, "dos entornos tienen la misma barra y el mismo acento");
  assert.doesNotMatch(sinComentarios(leer("brand/themes.css")), /#[0-9a-f]{3,8}\b/i, "themes.css solo usa var(--zm-…)");
  assert.match(leer("brand/themes.css"), /content: "Pruebas"/);
});

test("prod: el aspecto de la web pública no cambia por accidente", () => {
  // Cambiarlo necesita la confirmación de TechECS; entonces se actualiza también esta lista.
  assert.deepEqual(Object.fromEntries(Object.entries(TEMAS.prod).map(([k, v]) => [k, valor(v)])), {
    "--zm-env-barra": "#1D233D", "--zm-env-barra-texto": "#FCF7F2", "--zm-env-control": "#C4421F", "--zm-env-control-texto": "#FFFFFF", "--zm-env-acento": "#E05A36", "--zm-env-accion": "#C4421F", "--zm-env-accion-texto": "#FFFFFF",
  });
  // Marino sobre naranja en la barra es una excepción solo de admin (guía, apartado 6)
  for (const env of ["prod", "dev"]) assert.notEqual(valor(TEMAS[env]["--zm-env-barra"]), "#E05A36", env);
  // Las marcas de entorno (franja y etiqueta) son solo de dev
  assert.doesNotMatch(sinComentarios(leer("brand/themes.css")).replace(/\[data-env="dev"\]::(before|after)/g, ""), /::(before|after)/);
});

test("infografías y vídeos nuevos: mismos colores y letra que los ya publicados", () => {
  // Cambiarlos necesita la confirmación de TechECS; entonces se actualiza también esta lista.
  const py = leer("brand/infografias/marca.py");
  assert.match(py, /^NARANJA, MARINO, AMARILLO, CREMA, CIELO = "#E05A36", "#1D233D", "#F7C06D", "#FCF7F2", "#8ECAE6"$/m);
  assert.match(py, /^NARANJA_OSCURO = "#B8431F"/m);
  assert.match(py, /^GRIS = "#5B6270"/m);
  assert.match(py, /^BANDA = 72$/m);
  for (const f of ["BricolageGrotesque_48pt-Bold.ttf", "BricolageGrotesque_48pt-ExtraBold.ttf", "Inter_24pt-Regular.ttf", "Inter_24pt-Medium.ttf", "Inter_24pt-SemiBold.ttf", "Inter_24pt-Bold.ttf"]) assert.ok(py.includes(f), f);
});

test("contraste AA (4,5:1) en cada tema y en las combinaciones de la guía", () => {
  const pares = [["marino", "crema"], ["naranja-oscuro", "crema"], ["naranja-oscuro", "blanco"], ["gris-texto", "crema"], ["marino", "amarillo"], ["marino", "cielo"], ["marino", "fondo-bien"], ["marino", "fondo-atencion"], ["marino", "fondo-mal"]].map(([a, b]) => [`${a}/${b}`, color(a), color(b)]);
  // Sobre naranja la guía (apartado 3) solo admite texto grande, que en AA pide 3:1. Lo pequeño de la barra va en un control.
  const minimoBarra = t => (valor(t["--zm-env-barra"]) === color("naranja") ? 3 : 4.5);
  for (const [env, t] of Object.entries(TEMAS)) {
    assert.ok(contraste(valor(t["--zm-env-barra-texto"]), valor(t["--zm-env-barra"])) >= minimoBarra(t), `${env}: texto de la barra`);
    pares.push([`${env} control`, valor(t["--zm-env-control-texto"]), valor(t["--zm-env-control"])], [`${env} botón`, valor(t["--zm-env-accion-texto"]), valor(t["--zm-env-accion"])]);
    assert.ok(contraste(valor(t["--zm-env-acento"]), valor(t["--zm-env-barra"])) >= 3, `${env}: el acento no se distingue de la barra (3:1)`);
  }
  for (const [n, a, b] of pares) assert.ok(contraste(a, b) >= 4.5, `${n}: ${contraste(a, b).toFixed(2)}`);
});

test("contrato: no desaparece nada que puedan usar los demás repositorios", () => {
  const ahora = actual();
  for (const [tipo, lista] of Object.entries(JSON.parse(leer("sincronizar/contrato.json")))) {
    const faltan = lista.filter(x => !ahora[tipo].includes(x));
    assert.deepEqual(faltan, [], `${tipo}: se han quitado. Si es a propósito, node sincronizar/contrato.mjs`);
    const nuevos = ahora[tipo].filter(x => !lista.includes(x));
    assert.deepEqual(nuevos, [], `${tipo}: son nuevos. Añádelos con node sincronizar/contrato.mjs`);
  }
});

test("SVG sin scripts, eventos ni recursos externos", () => {
  const malo = /<\s*(script|foreignObject|iframe|embed|object|style|animate|set)\b|\son\w+\s*=|javascript:|<!(DOCTYPE|ENTITY)|(?:href|src)\s*=\s*["'](?!#|data:image\/(?:png|jpeg);)|url\(\s*["']?(?!#)/i;
  for (const f of archivos(/\.svg$/)) assert.doesNotMatch(leer(f), malo, f);
  const glifo = /^(?:<(?:path|circle|rect|line|polyline|polygon|ellipse)(?:\s+[a-z-]+="[-0-9a-zA-Z .,]*")+\s*\/>)+$/;
  for (const [k, g] of Object.entries(Z.G)) assert.match(g, glifo, `glifo ${k}`);
});

test("CSS sin importaciones, direcciones ni salidas de <style>", () => {
  for (const f of archivos(/\.css$/)) assert.doesNotMatch(sinComentarios(leer(f)), /@import|url\(|expression\(|javascript:|<\//i, f);
});

test("iconos.js no accede a la red, a cookies ni ejecuta texto", () => {
  assert.doesNotMatch(leer("brand/iconos.js"), /\b(fetch|XMLHttpRequest|WebSocket|sendBeacon|eval|Function|import|cookie|localStorage|sessionStorage|location)\b|https?:/);
});

test("tamaño: nada en brand/ pasa de 2,5 MB", () => {
  for (const f of archivos(/./)) assert.ok(statSync(join(RAIZ, f)).size < 2.5e6, f);
});

test("sincronización: destinos seguros, producción nunca se fusiona sola", () => {
  for (const [repo, c] of Object.entries(CONSUMIDORES)) {
    assert.ok(Object.keys(copias(repo)).length > 0, repo);
    assert.ok(c.comprobar.length > 0, `${repo} no tiene comprobaciones`);
    if (c.rama === "main") assert.equal(c.fusionar, false, `${repo}: main solo se fusiona con confirmación de TechECS`);
  }
  for (const f of ["../x", "/etc/x", ".github/workflows/x.yml", "a/../b", "", "CLAUDE.md", "a\\b"]) assert.equal(destinoSeguro(f), false, f);
});

test("sincronización: repetible, retira lo que deja de enviarse y no sigue enlaces", () => {
  const d = mkdtempSync(join(tmpdir(), "marca-"));
  try {
    sincronizar("zaramapa-estado", d);
    const uno = readFileSync(join(d, LOCK), "utf8"), lock = JSON.parse(uno);
    sincronizar("zaramapa-estado", d);
    assert.equal(readFileSync(join(d, LOCK), "utf8"), uno);
    writeFileSync(join(d, "viejo.svg"), "x");
    lock.archivos["viejo.svg"] = "x";
    writeFileSync(join(d, LOCK), JSON.stringify(lock));
    assert.ok(sincronizar("zaramapa-estado", d).includes("viejo.svg"));
    assert.throws(() => statSync(join(d, "viejo.svg")));
    rmSync(join(d, "site"), { recursive: true });
    symlinkSync(tmpdir(), join(d, "site"));
    assert.throws(() => sincronizar("zaramapa-estado", d), /enlace/);
  } finally { rmSync(d, { recursive: true, force: true }); }
});

test("los workflows coinciden con consumidores.json y fijan cada acción a un commit", () => {
  const dir = join(RAIZ, ".github/workflows");
  for (const f of readdirSync(dir)) for (const [, uso] of leer(`.github/workflows/${f}`).matchAll(/uses: (\S+)/g)) assert.match(uso, /^\.\/|@[0-9a-f]{40}$/, `${f}: ${uso}`);
  const tabla = f => Object.fromEntries([...leer(`.github/workflows/${f}`).matchAll(/- \{ repo: ([\w-]+), rama: (\w+)(?:, fusionar: (\w+))? \}/g)].map(m => [m[1], [m[2], m[3]]]));
  const esperado = Object.fromEntries(Object.entries(CONSUMIDORES).map(([r, c]) => [r, [c.rama, String(c.fusionar)]]));
  assert.deepEqual(tabla("sincronizar.yml"), esperado);
  assert.deepEqual(Object.fromEntries(Object.entries(tabla("comprobar.yml")).map(([r, [rama]]) => [r, rama])), Object.fromEntries(Object.entries(CONSUMIDORES).map(([r, c]) => [r, c.rama])));
});

test("los registros de Actions no enseñan la salida de los repositorios privados", () => {
  assert.match(leer("sincronizar/probar.mjs"), /oculto \? "ignore" : "inherit"/);
  assert.match(leer("sincronizar/probar.mjs"), /GITHUB_ACTIONS === "true"/);
  assert.doesNotMatch(leer(".github/workflows/comprobar.yml") + leer(".github/workflows/sincronizar.yml"), /pull_request_target/);
});
