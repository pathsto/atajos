---
original: c120eb0b59c1
---
# A template is for someone

You’ll finish with four documents chosen, an update someone else can read in a minute and a complete access request.

**You need:** a text editor and a new folder, `customer-practice/`. No earlier knowledge required.
**Time:** about 75 minutes, with a break marked in the exercise. It’s our estimate; we haven’t measured it yet.

A template is useful if it helps a person decide something. Before you open one, answer this: who will read it and what will they do next?

**Scope** is what’s in and what’s out of a version. An **eval** compares the answers with cases written beforehand. A **runbook** is a guide to resolving a known failure.

| Stage | What’s happening | Template |
|---|---|---|
| Understand | You’re about to talk for the first time to whoever made the request | [First meeting guide](../../../plantillas/01-primera-reunion.en.md) |
| Understand | You understand the problem and need to agree on what’s in | [Scope sheet](../../../plantillas/02-scope.en.md) |
| Understand | You need data or permissions from someone else | [Access and data request](../../../plantillas/03-accesos-y-datos.en.md) |
| Build | You want to know whether something works before you release or change it | [Cases for an eval](../../../plantillas/04-casos-para-una-eval.en.md) |
| Hand over and run | It will touch other people’s data or act in a system | [Security review](../../../plantillas/05-revision-de-seguridad.en.md) |
| All | A week of work has ended | [Weekly update](../../../plantillas/06-actualizacion-semanal.en.md) |
| All | You know you won’t make a date | [Delay notice with options](../../../plantillas/07-aviso-de-atraso.en.md) |
| Hand over and run | Someone else is taking over | [Runbook and handover](../../../plantillas/08-runbook-y-traspaso.en.md) |
| Hand over and run | The work is over and you want to know if it was worth it | [Closing review](../../../plantillas/09-revision-de-cierre.en.md) |

Each file says when not to use it and includes a complete example from a fictional workshop. The stage is the first one where it’s worth opening: you start filling in the security review, for example, as soon as you request access.

## Trimming

Copy the template and ask three questions of every row:

1. Who will use it?
2. Which decision changes if this fact changes?
3. What happens if I delete it?

If nobody uses it and nothing happens, delete it. If it’s useful to someone else, move it to another document.

## An example

A fictional flower shop asks you for a form that sorts bouquet orders. You’ll read a price sheet that’s public and you won’t store anyone’s data. You take the access template and end up with this:

| Row | Decision |
|---|---|
| What I need: to read the price sheet | Stays: it’s the request |
| Who can grant it and by when | Stays: without it, access won’t come |
| What personal data it includes | Stays, in one line: “None. I checked on Monday” |
| How to mask the data | Goes: there’s nothing to mask |

A row looking obvious isn’t reason enough to delete it. “None” answers the person who has to authorize it.
