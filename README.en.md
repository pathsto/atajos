# Paths To shortcuts

[Español](README.md) · [Paths To](https://pathsto.org)

A shortcut is a short course built around a specific question. Read a single part, practise with a case or follow the whole sequence. There are questions to answer from memory.

**[Failing well](atajos/fallar-bien/INICIO.en.md)** · How much failure can a service tolerate, and what can we learn when it breaks? Eight lessons covering Google SRE, Cloudflare, Netflix and Stripe. Published. No one has reviewed it yet; if you find a mistake, let us know.

**[Forward Deployed Engineer: from request to production](atajos/fde-produccion/INICIO.en.md)** · A customer asks for “an AI.” Learn to work out what they need, build an assistant that works and get it running with their team. A short course with readings, code, templates and simulated meetings. It has a quick path of about 17 hours, for people who already program, and a full path of about 28; the optional parts add about 11 more. Published. No one has reviewed it yet; if you find a mistake, let us know.

## Add a shortcut

1. Create a branch and a directory under `atajos/<id>/`. Choose a stable lowercase id with hyphens. Use [Failing well](atajos/fallar-bien/) as a model.
2. Add a `borrador` entry to [atajos.json](atajos.json) and the title under the same id in [atajos.en.json](atajos.en.json). The directory name matches the id.
3. Introduce the guiding question in `INICIO.md`. Set the title, version, languages, licence, review days and reading order in `capsulas.json`. The [app’s file names and schemas](https://github.com/pathsto/app/blob/main/docs/capsulas.md) let us validate each directory as a standalone course.
4. In `unidades/01-<unit>/01-<topic>/`, write the cards in `texto.md` separated by `##` headings. Develop one idea, include practice and close with `## Takeaway {llevarte}` in English. In `capsula.json`, use the id `<unit>/01`, status `borrador`, minutes, sources and one question with an explanation. Include a sample answer for open questions.
5. Record sources in `recursos.json` and cite them by id in each lesson. Date figures, distinguish reported findings from your proposals and label fictional cases. Leave `revisado` set to `null` until a person reviews the source.
6. Write an English version alongside each Spanish content file without machine translation. The `.en.md` files contain the full text. The `.en.json` files contain only text fields keyed by id or number. Review both versions before updating the `original` fingerprint.
7. Run validation and open a PR against `main`. For publication, review the lessons, update the introductions and set the index status to `publicado` and each lesson to `publicada`.

For [continuous reading](https://github.com/pathsto/app/blob/a19d44c22afc0ba5a5301e432aeedab7cfd725ee/docs/capsulas.md#lectura-continua-por-unidad-piloto-de-atajos), place a single `lecciones.json` next to `capsulas.json` for both languages. Each exercise needs a solution in a separate file. Catalogue validation fails if the manifest is invalid or if any reading, exercise or solution lacks an English translation with a valid, up-to-date fingerprint.

Validation also accepts a shortcut with stages and lessons in a single plan, `atajo.json`. Before adding one to the index, check the [guide (in Spanish)](https://github.com/pathsto/app/blob/main/docs/atajos.md) to see whether the site shows it yet. That plan replaces `capsulas.json`, `lecciones.json` and `unidades/`. Each directory has only one of the two plans.

## Local validation

With Node.js 24, run the following from the repository root using a sibling checkout of the app.

```sh
git clone https://github.com/pathsto/app.git ../app
git -C ../app checkout 3658669eed4dff44ad0601e9c08788a38c0b113b
(cd ../app && npm ci --workspaces=false --omit=dev --ignore-scripts --no-audit --no-fund)
node tools/validar.mjs ../app
APP=../app node --test tools/validar.test.mjs
node ../app/tools/traducir.mjs atajos/fallar-bien
```

The last command reports the course fingerprints. The validator reports the new index fingerprint when the index changes. It also checks directories, source references and English coverage. GitHub Actions runs validation on every PR and on pushes to `main`. On every PR it also builds the site with the app from `main` and fails if a page is over the size limit.

Original material is available under [CC BY-SA 4.0](LICENSE). Linked works retain their own licences. For Google’s SRE book and workbook (CC BY-NC-ND 4.0), we explain concepts in our own words and link to the originals.
