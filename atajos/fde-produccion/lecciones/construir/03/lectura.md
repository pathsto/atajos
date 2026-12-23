# La misma corrida, dos veces

- **Qué necesitás:** los pasos 1 y 2 completos, y haber usado alguna vez `INSERT`, `SELECT` y `UPDATE` en SQL.
- **Qué queda hecho:** una base SQLite que podés volver a cargar sin que cambie, y la frase del problema con su causa.
- **Tiempo:** entre 90 minutos y 2 horas, sin medir.

La oficina le paga al repartidor cada visita en la que no había nadie. El primer aviso del lunes es uno de esos: E-501, ausente, P-306. La app lo mandó dos veces. Si el programa suma una visita por aviso, paga dos. No es una rareza de esta app: Stripe, que procesa pagos, advierte que un mismo aviso puede llegar más de una vez y en otro orden, y sugiere guardar los identificadores ya procesados.

Y hay otro repetido menos visible: vos. Vas a correr la importación de nuevo porque se cortó la luz, porque llegó un archivo corregido o porque no te acordás si ya la corriste. Que se pueda repetir sin cambiar el resultado se llama **idempotencia**.

## Anotar qué se procesó

Cada aviso tiene un número de evento, y la tabla `eventos` lo usa como clave primaria: no admite dos iguales. En SQLite podés pedir que, si ya estaba, la inserción no haga nada:

```sql
INSERT INTO eventos (...) VALUES (...) ON CONFLICT (evento) DO NOTHING
```

`rowcount` dice cuántas filas entraron, 1 o 0. Con eso sabés si el aviso era nuevo.

La tabla `visitas_a_pagar` no tiene ninguna clave que la proteja. Es a propósito: así se nota si tu código paga dos veces.

## Las dos escrituras, juntas

Un aviso «ausente» escribe en dos tablas. Imaginá que se corta la luz entre una y otra.

- Si `eventos` ya quedó guardado, al volver el programa ve que E-501 está procesado y lo saltea. La visita no se paga nunca.
- Si primero quedó la visita, al volver se agrega otra. Se paga dos veces.

La salida es una **transacción**: las dos escrituras quedan, o no queda ninguna. En Python, `with con:` confirma al terminar el bloque y deshace todo si adentro hubo un error.

```python
with con:
    ...  # guardar el evento
    ...  # si es nuevo y es «ausente», sumar la visita
```

Una transacción cubre tablas de la misma base. No alcanza a un mensaje de WhatsApp que ya salió.

## Lo que se rehace y lo que se acumula

La tabla `situacion`, con el estado de cada pedido, se borra y se arma entera en cada corrida a partir de `eventos`. Por eso no importa en qué orden llegaron. `visitas_a_pagar` acumula de a una, y ahí cada aviso tiene que contar una sola vez.

Para seguir: la documentación de `sqlite3` de Python explica cómo confirma y deshace `with con:`, la de UPSERT de SQLite, qué hace `ON CONFLICT`, y la de Stripe, qué hacer con los avisos repetidos. Los enlaces están en las [fuentes](../../../recursos.json).
