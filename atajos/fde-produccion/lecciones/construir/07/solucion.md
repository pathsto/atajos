# Parte uno

1. En la respuesta al pedido 2, `tools/list`. Ahí viene `inputSchema`, con el patrón `^P-[0-9]{3}$`.
2. El 4 recibe `error`: «Unknown tool». El protocolo no pudo hacer la llamada porque esa herramienta no existe. El 5 recibe un `result` con `isError: true`: la herramienta existe, corrió y rechazó el dato. Ese texto le vuelve al modelo, que puede corregirse y pedir bien.
3. El **6**. Trajo el estado del P-301, que es de otra persona. Es una lectura, con un número válido, y los otros límites la dejan pasar.

# Parte dos

Una solución:

```python
def buscar(con, pedido, cliente):
    fila = con.execute(
        "SELECT s.pedido, s.estado, s.respaldo, s.momento FROM pedidos p JOIN situacion s USING (pedido)"
        " WHERE s.pedido = ? AND p.cliente = ?", (pedido, cliente)).fetchone()
    return dict(fila) if fila else None
```

También sirve buscar primero el cliente del pedido y comparar en Python, si devolvés `None` cuando no coincide.

Con la corrección, el pedido 6 recibe «No hay un pedido con ese número para este cliente». El 3 sigue igual, y hay que mirarlo: un límite que además rechaza lo válido no sirve.

Si agregaste el control en `servidor.py` en lugar de `consulta.py`, `cliente.py` va a mostrar lo correcto y las pruebas van a seguir fallando, porque prueban `buscar`.

# Parte tres

7. Vuelve el agujero. Un modelo que obedeció puede mandar el cliente dueño del P-301. El dato que decide el permiso no puede venir de donde viene el texto ajeno.
8. Se ganaría una explicación más clara para quien se equivocó de número. Se perdería que cualquiera puede averiguar qué números existen, probando de a uno. En la sodería alcanza con que la oficina vea el motivo en su propio registro.
9. No. Un programa y una consulta: una función alcanza. Cambiaría si apareciera otra aplicación que necesita lo mismo.

# Parte cuatro

Están mal la 1, la 3 y la 5.

- **1.** Leer el pedido de otro también es leer. Lo que lo frena es comparar con el cliente que se está atendiendo.
- **3.** `readOnlyHint` es un aviso. Lo que impide escribir es que no exista una herramienta para eso y que la base lo rechace.
- **5.** MCP lleva los pedidos y no revisa de dónde salió la idea. El mensaje puede influir igual. Lo que está acotado es qué se consigue.

# Revisalo sin ayuda

- Las seis pruebas dan `OK` con tu código, y viste fallar dos antes.
- Podés señalar en la salida el mensaje exacto donde se frena cada pedido obediente.
- Tu `buscar` no recibe del modelo quién es el cliente.
- Podés decir qué le falta a este servidor para un trabajo real.

Los nombres de los pedidos y las respuestas salen de una corrida de este código. No muestran cómo se comporta un modelo.
