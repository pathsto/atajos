import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.argv[2] ?? "../app");
const herramienta = nombre => import(pathToFileURL(join(app, "tools", nombre + ".mjs")));
const { validarContenido } = await herramienta("validar");
const { extraer, tipoJson, frontmatter, huellaMd } = await herramienta("idiomas");
const leer = ruta => readFileSync(ruta, "utf8");
const json = ruta => JSON.parse(leer(ruta));

// La app permite completar una traducción parcial con texto del original.
// En este repo pedimos todos los campos en los dos idiomas.
function comprobarTextos(original, ingles, ruta) {
  if (typeof original === "string") {
    assert(typeof ingles === "string" && ingles.trim(), ruta);
    return;
  }
  assert.deepEqual(Object.keys(ingles).sort(), Object.keys(original).sort(), ruta);
  for (const [clave, valor] of Object.entries(original))
    comprobarTextos(valor, ingles[clave], ruta + "." + clave);
}

// Cada carpeta tiene un solo plan: capsulas.json o atajo.json. Los nombres salen de la app.
const PLANES = ["capsulas.json", "atajo.json"];
function planDe(dir) {
  const hay = PLANES.filter(nombre => existsSync(join(dir, nombre)));
  assert.equal(hay.length, 1, dir + ": " + (hay.length ? "tiene " + hay.join(" y ") + "; dejá uno solo" : "falta el plan, " + PLANES.join(" o ")));
  return hay[0];
}

const indice = json("atajos.json");
const en = json("atajos.en.json");
const huella = huellaMd(JSON.stringify(indice));
assert.equal(en.original, huella, 'atajos.en.json necesita revisión. Huella actual ' + huella);
const ids = indice.atajos.map(a => a.id);
assert(ids.length && new Set(ids).size === ids.length, "Índice vacío o con ids repetidos");
const carpetas = readdirSync("atajos", { withFileTypes: true }).filter(d => d.isDirectory());
assert.deepEqual(carpetas.map(d => d.name).sort(), ids.sort(), "Revisá las carpetas del índice");
assert.deepEqual(Object.keys(en.atajos).sort(), ids, "Revisá el índice en inglés");

for (const a of indice.atajos) {
  assert.equal(a.carpeta, a.id);
  assert(["borrador", "publicado"].includes(a.estado), a.id);
  const dir = resolve("atajos", a.carpeta);
  const archivoPlan = planDe(dir);
  const plan = json(join(dir, archivoPlan));
  assert.equal(plan.id, a.id, dir + ": el plan dice el id " + plan.id);
  assert.equal(plan.repo, "pathsto/atajos", dir + ": repo");
  assert.equal(plan.licencia, "CC-BY-SA-4.0", dir + ": la licencia tiene que ser CC-BY-SA-4.0 y dice " + plan.licencia);
  assert.deepEqual(plan.idiomas, ["es", "en"], dir + ": idiomas");
  assert.equal(plan.titulo, a.titulo, dir + ": el título no es el del índice");
  assert.equal(json(join(dir, archivoPlan.replace(".json", ".en.json"))).titulo, en.atajos[a.id].titulo, dir + ": el título en inglés no es el del índice");
  for (const ruta of readdirSync(dir, { recursive: true }))
    if (/\.en\.(md|json)$/.test(ruta)) assert(existsSync(join(dir, ruta.replace(/\.en\.(md|json)$/, ".$1"))), join(dir, ruta) + ": falta el original de esta traducción");
  const { errores, avisos, traducciones } = validarContenido(dir, plan.repo, new Map());
  for (const aviso of avisos) console.warn(aviso);
  assert(!errores.length, errores.join("\n"));
  // En atajo.json todas las lecciones están escritas: lo exige el esquema de la app.
  for (const unidad of plan.unidades ?? [])
    for (const pieza of unidad.capsulas) assert(pieza.carpeta, pieza.titulo);

  for (const unidad of traducciones) {
    for (const archivo of unidad.archivos) {
      const ruta = join(unidad.dir, archivo.traduccion);
      assert.equal(archivo.estado, "al-dia", ruta + " · " + archivo.estado + " · " + archivo.huella);
      assert(!archivo.avisos.length, ruta + " · " + archivo.avisos.join(", "));
      if (ruta.endsWith(".md")) {
        assert(frontmatter(leer(ruta)).cuerpo.trim(), ruta);
        assert(leer(join(unidad.dir, archivo.archivo)).trim(), archivo.archivo);
        continue;
      }
      const original = json(join(unidad.dir, archivo.archivo));
      const { original: marca, ...textos } = json(ruta);
      comprobarTextos(extraer(tipoJson(archivo.archivo), original), textos, ruta);
      if (archivo.archivo === "capsula.json") {
        assert([2, 3].includes(original.minutos), ruta);
        assert.equal(original.preguntas.length, 1, ruta);
        if (a.estado === "publicado") assert.equal(original.estado, "publicada", ruta);
      }
    }
  }
  console.log(a.id + " · ES/EN OK");
}
