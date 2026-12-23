---
original: 6f51798d67bf
---
# Forward Deployed Engineer: from request to production

By the end you’ll be able to take a request as vague as “we want an AI” and turn it into something another person uses without you: find the problem, measure it, agree on what goes in, build it and hand it over. You’ll practice by building an assistant in Python for a fictional soda and water delivery business. It checks each complaint, suggests a reply and sends nothing until a person approves it.

That’s the job of a **Forward Deployed Engineer**: someone who writes software a customer uses in their real work, inside that customer’s systems and permissions, and answers for the result. [What a Forward Deployed Engineer is](./lecciones/entender/01/lectura.en.md) covers where the job came from and what people disagree about. The course is useful even if your role has another name. It doesn’t prepare you for an interview or promise you a job.

A short course with readings, code and simulated meetings. It has a quick path of about 17 hours and a full path of about 28 with one final project. The optional parts add about 11 more.

Published. No one has reviewed it yet; if you find a mistake, let us know.

## Choose a path

Both use the same lessons. The hours are estimates: we haven’t timed them with readers yet.

**Quick path, about 17 hours.** For people who already program and want to work through a case from start to finish. It has eleven lessons: 3, 4 and 6 from the first stage; 1, 2, 4 and 6 from the second; 1 and 2 from the third; 4 from the fourth, and the final project in code at the end. You need to know how to program in Python and to have used SQL. In the lessons, FDE is short for Forward Deployed Engineer, and Palantir is the software company the job is associated with. The first reading mentions a morning at the delivery business’s office: you’ll get a summary of it before the next lesson.

**Full path, about 28 hours with one final project.** For people who also want to practice loading data without duplicates, the security review and more conversations with customers, or who would rather finish with the project that has no code. It has 31 lessons: twenty required ones, two final projects to choose one from, and nine optional ones, which add about 11 hours more.

The quick path skips this:

- The history of the job and the morning at the office. Before lesson 4 of the first stage you get a summary of that morning.
- “Choosing what’s worth building”: which of several requests goes first.
- “Run it twice without duplicates.” Before “A draft waits for a sign-off” you copy that code ready-made.
- The practice on permissions and security review.
- “Testing it alongside the real work”: comparing the assistant with what the office did, before anyone uses it.
- Everything in the fourth stage except a first meeting: negotiating a version, announcing a delay, getting the team to use it and the final project with a customer are left out.
- All the optional lessons.

“Building on systems that aren’t yours” is read in three goes, and one of its stopping points says you can now do lessons 3 and 4. On the quick path, read up to the first stopping point and do 2; read up to the second and do 4; then finish the reading and move on to 6.

If you want to carry on after the quick path, start with [Run it twice without duplicates](./lecciones/construir/03/lectura.en.md): you’ll write the part you copied.

## Before you start

For the part with code you need Python 3.11 or newer, a terminal and some experience writing short programs with functions, lists, dictionaries and `for`. Quick test: if you can loop over a list of dictionaries and count how many have `"tipo": "reclamo"`, you’re ready. There’s nothing to install and no accounts to create.

Two lessons expect you to have used `INSERT`, `SELECT` and `UPDATE` in SQL. If you never have, practice them before “Run it twice without duplicates,” or copy steps 3 and 4 from `solucion/` and carry on.

If you don’t program, you can follow a selection of lessons, about 18 hours long without the optional ones. You follow it from the course plan: what you do is saved, but the site won’t mark the shortcut as finished. These are the lessons:

1. The first stage, without lesson 4.
2. From “Building it,” lesson 1 and the readings of lessons 4 and 6.
3. From “Handing it over and running it,” lesson 1, the reading of lesson 2, and lessons 3 and 4.
4. The fourth stage and the final project with a customer.

You can skip over the code in those readings. The final project with a customer doesn’t use it.

From the fourth lesson on, “Continue” also suggests the ones this selection skips. When that happens, choose the next one in [The stages](#etapas). The final project with a customer completes the selection, not the whole shortcut.

The customers, the data and the conversations are fictional. So is the project’s language model: it replies with answers written in advance, so what you measure there says nothing about a real model.

## How long it takes

The quick path, about 17 hours. The full path, about 28 with one final project; the optional parts add about 11 more, and you can skip them. It may take longer if you’re new to programming. That’s several weeks if you give it a few hours a week. All of this is an estimate: we haven’t timed it with readers yet.

Do each practice before opening the solution, then answer the questions from memory.

## 1. Understanding the request

What’s happening to the customer, how much it matters and what goes into the first version. Read 3 in two goes: up to the first stopping point before 4, and the rest before 5.

1. [What a Forward Deployed Engineer is](./lecciones/entender/01/lectura.en.md) · **Reading** · 29 min
2. [A morning at the office](./lecciones/entender/02/lectura.en.md) · [Practice](./lecciones/entender/02/practica.en.md) · 40 min
3. [From the request to the problem](./lecciones/entender/03/lectura.en.md) · **Reading** · 30 min
4. [Look at the data and write down the number](./lecciones/entender/04/lectura.en.md) · [Practice](./lecciones/entender/04/practica.en.md) · 75 min
5. [Choosing what’s worth building](./lecciones/entender/07/lectura.en.md) · [Practice](./lecciones/entender/07/practica.en.md) · 60 min
6. [Agreeing on the scope](./lecciones/entender/05/lectura.en.md) · [Practice](./lecciones/entender/05/practica.en.md) · 50 min
7. [The empty courts](./lecciones/entender/06/lectura.en.md) · [Practice](./lecciones/entender/06/practica.en.md) · 60 min · **optional**

## 2. Building it

The delivery business’s assistant, in code. Read 1 in three goes, following its stopping points: before 2, before 3 and after 4.

1. [Building on systems that aren’t yours](./lecciones/construir/01/lectura.en.md) · **Reading** · 28 min
2. [Every order with its backing](./lecciones/construir/02/lectura.en.md) · [Practice](./lecciones/construir/02/practica.en.md) · 105 min
3. [Run it twice without duplicates](./lecciones/construir/03/lectura.en.md) · [Practice](./lecciones/construir/03/practica.en.md) · 105 min
4. [A draft waits for a sign-off](./lecciones/construir/04/lectura.en.md) · [Practice](./lecciones/construir/04/practica.en.md) · 75 min
5. [Why the reply failed](./lecciones/construir/05/lectura.en.md) · [Practice](./lecciones/construir/05/practica.en.md) · 40 min · **optional**
6. [Compare two versions and stop one](./lecciones/construir/06/lectura.en.md) · [Practice](./lecciones/construir/06/practica.en.md) · 105 min
7. [Connecting the assistant with MCP](./lecciones/construir/07/lectura.en.md) · [Practice](./lecciones/construir/07/practica.en.md) · 75 min · **optional**

**Halfway goal, about 12 hours into the full path.** If you stop here, you already have a problem with its number, a scope and an assistant that sends nothing without approval.

## 3. Handing it over and running it

What it takes for someone else to use it without you. Read 1 before 2; it’s long and has three places to stop.

1. [Working when you’re not there](./lecciones/operar/01/lectura.en.md) · **Reading** · 29 min
2. [Logs, outages and cost](./lecciones/operar/02/lectura.en.md) · [Practice](./lecciones/operar/02/practica.en.md) · 140 min
3. [Permissions and security review](./lecciones/operar/03/lectura.en.md) · [Practice](./lecciones/operar/03/practica.en.md) · 50 min
4. [Testing it alongside the real work](./lecciones/operar/07/lectura.en.md) · [Practice](./lecciones/operar/07/practica.en.md) · 70 min
5. [When something changes](./lecciones/operar/04/lectura.en.md) · [Practice](./lecciones/operar/04/practica.en.md) · 75 min · **optional**
6. [Someone else can run it and argue with it](./lecciones/operar/05/lectura.en.md) · [Practice](./lecciones/operar/05/practica.en.md) · 150 min · **optional**

## 4. Using it with a customer

Conversations with other fictional customers, to practice out loud. In 1, leave everything from “Closing” on until after your final project.

1. [Working in someone else’s place](./lecciones/cliente/01/lectura.en.md) · **Reading** · 28 min
2. [A real business](./lecciones/cliente/02/lectura.en.md) · [Practice](./lecciones/cliente/02/practica.en.md) · 55 min · **optional**
3. [Choosing and trimming a document](./lecciones/cliente/03/lectura.en.md) · [Practice](./lecciones/cliente/03/practica.en.md) · 75 min · **optional**
4. [Preparing and holding a first meeting](./lecciones/cliente/04/lectura.en.md) · [Practice](./lecciones/cliente/04/practica.en.md) · 90 min
5. [From the conversation to the problem](./lecciones/cliente/05/lectura.en.md) · [Practice](./lecciones/cliente/05/practica.en.md) · 90 min · **optional**
6. [Negotiating a first version](./lecciones/cliente/06/lectura.en.md) · [Practice](./lecciones/cliente/06/practica.en.md) · 85 min
7. [Announcing a delay, twice](./lecciones/cliente/07/lectura.en.md) · [Practice](./lecciones/cliente/07/practica.en.md) · 100 min
8. [Getting the team to use it once you leave](./lecciones/cliente/10/lectura.en.md) · [Practice](./lecciones/cliente/10/practica.en.md) · 60 min
9. [Correcting your work with a good source](./lecciones/cliente/08/lectura.en.md) · [Practice](./lecciones/cliente/08/practica.en.md) · 45 min · **optional**

## To finish, choose a final project

Both are new cases with no steps, and each takes around five hours. Do one to finish the course and leave the other for later.

- [Final project in code · Second case, no guide](./lecciones/operar/06/lectura.en.md) · [Practice](./lecciones/operar/06/practica.en.md) · 300 min. A program and a page with your recommendation.
- [Final project with a customer · The request changes halfway](./lecciones/cliente/09/lectura.en.md) · [Practice](./lecciones/cliente/09/practica.en.md) · 315 min. A meeting and six documents, no programming.

## What you’ll use

- [Project guide](./proyecto/LEEME.en.md): how to download it, the commands and what’s made up.
- Templates: [first meeting](./plantillas/01-primera-reunion.en.md), [scope](./plantillas/02-scope.en.md), [access and data](./plantillas/03-accesos-y-datos.en.md), [cases for an eval](./plantillas/04-casos-para-una-eval.en.md), [security review](./plantillas/05-revision-de-seguridad.en.md), [weekly update](./plantillas/06-actualizacion-semanal.en.md), [delay notice](./plantillas/07-aviso-de-atraso.en.md), [runbook and handover](./plantillas/08-runbook-y-traspaso.en.md) and [closing review](./plantillas/09-revision-de-cierre.en.md).
- [How to use the simulated meetings](./simulaciones/COMO-USARLAS.en.md), with a person or with an AI assistant.
- [Library](./biblioteca.en.md): what to read depending on what got you stuck.

[Sources and links](recursos.json)
