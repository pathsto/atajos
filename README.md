# Atajos de Paths To

[English](README.en.md) · [Paths To](https://pathsto.org)

Un atajo es un curso corto que responde una pregunta concreta. Podés leer una parte suelta, practicar con un caso o seguir el recorrido completo. Hay preguntas para contestar de memoria.

**[Fallar bien](atajos/fallar-bien/INICIO.md)** · ¿Cuánto puede fallar un servicio y qué podemos aprender cuando falla? Ocho cápsulas sobre Google SRE, Cloudflare, Netflix y Stripe. Publicado. Ninguna persona lo revisó todavía; si encontrás un error, avisanos.

**[Forward Deployed Engineer: del pedido a producción](atajos/fde-produccion/INICIO.md)** · Un cliente pide «una IA». Aprendé a entender qué necesita, construir un asistente que funcione y dejarlo andando con su equipo. Un curso corto con lecturas, código, plantillas y reuniones simuladas. Tiene un recorrido rápido de unas 17 horas, para quien ya programa, y uno completo de unas 28; lo optativo suma unas 11 más. Publicado. Ninguna persona lo revisó todavía; si encontrás un error, avisanos.

## Cómo sumar un atajo

1. Creá una rama y una carpeta en `atajos/<id>/`. Elegí un identificador estable en minúsculas con guiones. Usá [Fallar bien](atajos/fallar-bien/) como modelo.
2. Agregá la entrada con estado `borrador` en [atajos.json](atajos.json) y el título bajo el mismo id en [atajos.en.json](atajos.en.json). La carpeta se llama igual que el id.
3. Presentá la pregunta guía en `INICIO.md`. En `capsulas.json` definí el título, la versión, los idiomas, la licencia, los días de repaso y el orden de lectura. Conservamos los [nombres y esquemas de la app](https://github.com/pathsto/app/blob/main/docs/capsulas.md) para validar cada carpeta como un curso independiente.
4. En `unidades/01-<unidad>/01-<tema>/`, escribí las tarjetas en `texto.md` separadas por títulos `##`. Desarrollá una idea, proponé una práctica y cerrá con `## Para llevarte {llevarte}`. En `capsula.json` usá el id `<unidad>/01`, estado `borrador`, minutos, fuentes y una pregunta con explicación. En una pregunta abierta agregá la respuesta modelo.
5. Registrá las fuentes en `recursos.json` y citalas por id en cada cápsula. Fechá las cifras, distinguí lo que informa la fuente de lo que proponés y rotulá los casos ficticios. Dejá `revisado` en `null` hasta la revisión humana.
6. Escribí la versión inglesa de cada archivo de contenido junto al original, sin traducción automática. Los `.en.md` llevan el texto completo. Los `.en.json` contienen solo textos, agrupados por id o número. Revisá las dos versiones antes de actualizar la huella `original`.
7. Ejecutá la validación y abrí un PR a `main`. Para publicar, revisá las cápsulas, actualizá las portadas y cambiá el estado del índice a `publicado` y el de cada cápsula a `publicada`.

Si agregás [lectura continua](https://github.com/pathsto/app/blob/a19d44c22afc0ba5a5301e432aeedab7cfd725ee/docs/capsulas.md#lectura-continua-por-unidad-piloto-de-atajos), poné un único `lecciones.json` junto a `capsulas.json` para ambos idiomas. Cada práctica necesita su solución en otro archivo. La validación del catálogo falla si el manifiesto es inválido o si alguna lectura, práctica o solución carece de traducción al inglés con una huella válida y al día.

La validación también acepta un atajo con etapas y lecciones en un solo plan, `atajo.json`. Antes de sumar uno al índice, fijate en la [guía](https://github.com/pathsto/app/blob/main/docs/atajos.md) si el sitio ya lo muestra. Ese plan reemplaza a `capsulas.json`, `lecciones.json` y `unidades/`. Cada carpeta lleva uno solo de los dos planes.

## Validación local

Con Node.js 24, desde la raíz del repo y con una copia de la app en una carpeta hermana, ejecutá lo siguiente.

```sh
git clone https://github.com/pathsto/app.git ../app
git -C ../app checkout 3658669eed4dff44ad0601e9c08788a38c0b113b
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node tools/validar.mjs ../app
APP=../app node --test tools/validar.test.mjs
node ../app/tools/traducir.mjs atajos/fallar-bien
```

El último comando informa las huellas del curso. El validador indica la huella nueva del índice si cambió. También comprueba las carpetas, las fuentes y la cobertura en inglés. GitHub Actions ejecuta la validación en cada PR y al integrar en `main`. En cada PR también arma el sitio con la app de `main` y falla si una página pasa el tope de peso.

El material propio se distribuye bajo [CC BY-SA 4.0](LICENSE). Las obras enlazadas conservan sus licencias. Para el libro de SRE de Google y su cuaderno de trabajo (CC BY-NC-ND 4.0) explicamos conceptos con palabras propias y enlazamos los originales.
