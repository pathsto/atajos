// Prueba tools/validar.mjs con los dos formatos juntos: los atajos de este repo y el ejemplo con atajo.json de la app.
// Uso: APP=../app node --test tools/validar.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, rmSync, symlinkSync, unlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const app = resolve(process.env.APP ?? "../app");
const { huellaMd } = await import(pathToFileURL(join(app, "tools/idiomas.mjs")));
const ejemplo = join(app, "tools/fixtures/atajo-lecciones/atajos/entregas-a-tiempo");
const NUEVO = "atajos/entregas-a-tiempo";
const json = ruta => JSON.parse(readFileSync(ruta, "utf8"));

/** Una copia del repo con el ejemplo sumado al índice. cambiar recibe cómo leer y guardar sus JSON. */
function validar(t, cambiar = () => {}) {
  const dir = mkdtempSync(join(tmpdir(), "atajos-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  for (const x of ["atajos", "atajos.json", "atajos.en.json"]) cpSync(x, join(dir, x), { recursive: true });
  cpSync(ejemplo, join(dir, NUEVO), { recursive: true });
  const editar = (ruta, fn) => {
    const datos = json(join(dir, ruta));
    writeFileSync(join(dir, ruta), JSON.stringify(fn(datos) ?? datos));
  };
  const indice = fn => {
    editar("atajos.json", fn);
    editar("atajos.en.json", en => { en.original = huellaMd(JSON.stringify(json(join(dir, "atajos.json")))); });
  };
  const plan = json(join(dir, NUEVO, "atajo.json"));
  indice(i => { i.atajos.push({ id: plan.id, carpeta: plan.id, estado: "borrador", titulo: plan.titulo }); });
  editar("atajos.en.json", en => { en.atajos[plan.id] = { titulo: json(join(dir, NUEVO, "atajo.en.json")).titulo }; });
  cambiar({ dir, indice, editar, en: ruta => join(dir, NUEVO, ruta), plan: fn => editar(NUEVO + "/atajo.json", fn) });
  const { status, stdout, stderr } = spawnSync(process.execPath, [resolve("tools/validar.mjs"), app], { cwd: dir, encoding: "utf8" });
  // Sin los avisos, que van antes.
  return { status, stdout, stderr: stderr.slice(stderr.indexOf("AssertionError")) };
}

test("los dos formatos juntos son válidos", t => {
  const { status, stdout, stderr } = validar(t);
  assert.equal(status, 0, stderr);
  assert.match(stdout, /fallar-bien · ES\/EN OK/);
  assert.match(stdout, /entregas-a-tiempo · ES\/EN OK/);
});

/** Suma una línea a una lectura y a su traducción, con la huella al día. */
const agregar = linea => ({ en }) => {
  const [es, ingles] = ["lecciones/pedido/02/lectura.md", "lecciones/pedido/02/lectura.en.md"].map(en);
  const vieja = huellaMd(readFileSync(es, "utf8"));
  writeFileSync(es, readFileSync(es, "utf8") + "\n" + linea + "\n");
  writeFileSync(ingles, readFileSync(ingles, "utf8").replace(vieja, huellaMd(readFileSync(es, "utf8"))) + "\n" + linea + "\n");
};
const leccion = (plan, i, j) => plan.etapas[i].lecciones[j];
for (const [nombre, cambiar, error] of [
  ["dos planes en una carpeta", ({ dir, en }) => cpSync(join(dir, "atajos/fallar-bien/capsulas.json"), en("capsulas.json")), /tiene capsulas\.json y atajo\.json; dejá uno solo/],
  ["ningún plan", ({ en }) => unlinkSync(en("atajo.json")), /falta el plan, capsulas\.json o atajo\.json/],
  ["un id repetido en el índice", ({ indice }) => indice(i => { i.atajos[1].id = i.atajos[1].carpeta = i.atajos[0].id; }), /ids repetidos/],
  ["el id de otro atajo en el plan", ({ plan }) => plan(p => { p.id = "fallar-bien"; }), /entregas-a-tiempo: el plan dice el id fallar-bien/],
  ["una carpeta fuera del índice", ({ indice }) => indice(i => { i.atajos.pop(); }), /Revisá las carpetas del índice/],
  ["sin licencia", ({ plan }) => plan(p => { delete p.licencia; }), /la licencia tiene que ser CC-BY-SA-4\.0 y dice undefined/],
  ["una lección sin traducción", ({ en }) => unlinkSync(en("lecciones/pedido/02/lectura.en.md")), /pedido\/02: falta la traducción al inglés/],
  ["una traducción sin original", ({ en }) => unlinkSync(en("lecciones/pedido/02/lectura.md")), /lectura\.en\.md: falta el original/],
  ["recursos.en.json sin recursos.json", ({ en }) => unlinkSync(en("recursos.json")), /recursos\.en\.json: falta el original/],
  ["HTML en una lección", agregar("<script>alert(1)</script>"), /HTML/],
  ["un enlace a un archivo que no existe", agregar("[x](no-existe.md)"), /no-existe\.md/],
  ["un índice en inglés viejo", ({ editar }) => editar("atajos.en.json", e => { e.original = "0"; }), /atajos\.en\.json necesita revisión/],
  ["otro título en el índice", ({ indice }) => indice(i => { i.atajos[1].titulo = "Otro"; }), /el título no es el del índice/],
  ["una traducción vieja", ({ en }) => writeFileSync(en("lecciones/pedido/02/lectura.md"), "# Otra cosa\n\nTexto nuevo.\n"), /lectura\.en\.md · desactualizada/],
  ["un texto sin traducir", ({ editar }) => editar(NUEVO + "/atajo.en.json", e => { delete e.nota_tiempo; }), /nota_tiempo/],
  ["una ruta que sale de la carpeta", ({ plan }) => plan(p => { p.archivos.push("../../atajos.json"); }), /ruta fuera del atajo o inválida: \.\.\/\.\.\/atajos\.json/],
  ["una ruta absoluta", ({ plan }) => plan(p => { leccion(p, 0, 1).lectura = "/etc/hosts.md"; }), /ruta fuera del atajo o inválida: \/etc\/hosts\.md/],
  ["un enlace simbólico", ({ en }) => { unlinkSync(en("proyecto/contar.py")); symlinkSync("/etc/hosts", en("proyecto/contar.py")); }, /enlace simbólico: proyecto\/contar\.py/],
  ["optativa y a elección a la vez", ({ plan }) => plan(p => { leccion(p, 0, 2).grupo_eleccion = "cierre"; }), /no puede ir junto con optativa/],
  ["un grupo de una sola lección", ({ plan }) => plan(p => { for (const l of p.etapas.flatMap(e => e.lecciones).filter(l => l.grupo_eleccion).slice(1)) { delete l.grupo_eleccion; delete l.ficha; } }), /grupo de elección cierre tiene una sola lección/],
]) test("rechaza " + nombre, t => {
  const { status, stderr } = validar(t, cambiar);
  assert.equal(status, 1);
  assert.match(stderr, error);
});
