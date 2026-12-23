# El código

```python
def procesar(con, aviso):
    with con:
        nuevo = con.execute(
            "INSERT INTO eventos (evento, pedido, cliente, momento, estado)"
            " VALUES (:evento, :pedido, :cliente, :momento, :estado)"
            " ON CONFLICT (evento) DO NOTHING", aviso).rowcount == 1
        if nuevo and aviso["estado"] == "ausente":
            con.execute("INSERT INTO visitas_a_pagar (pedido, momento) VALUES (:pedido, :momento)", aviso)
    return nuevo
```

`guardar_pedidos` usa `ON CONFLICT (pedido) DO UPDATE` para quedarse con el dato nuevo. Está en [paso3_guardar.py](../../../proyecto/solucion/paso3_guardar.py). Buscar el evento con un `SELECT` y confirmar todo junto al final también es correcto para un programa que corre solo. Si dos copias corrieran a la vez, la clave primaria evitaría el duplicado y una de las dos recibiría un error.

La salida real:

```text
CORRIDA 1: 55 avisos nuevos, 4 repetidos
  pedidos           60
  eventos           55
  visitas_a_pagar    7
  situacion         60
CORRIDA 2: 0 avisos nuevos, 59 repetidos
  pedidos           60
  eventos           55
  visitas_a_pagar    7
  situacion         60
  ¿Quedó todo igual? sí
RECLAMOS: 16
  confirmado        10
  inferido           1
  sin resolver       5
```

# Rompelo a propósito

La primera corrida deja **8** visitas: las 7 y una de más, por el aviso repetido de E-501. La segunda deja **16**, porque vuelve a sumar las 8. `ver.py` contesta «¿Quedó todo igual? NO». Si solo hubieras corrido una vez, 8 en lugar de 7 habría pasado por bueno.

# Con el resultado a la vista

**A.** No sobra. La séptima es la de P-341: a las 09:20 no había nadie y a las 15:30 se entregó. Su estado actual es «entregado», pero la visita fallida ocurrió y se paga. El estado y la lista de hechos contestan preguntas distintas.

**B.** Una respuesta posible: «Esa semana, quien reclamó y tuvo respuesta esperó una mediana de 85 minutos. En 10 de los 16 reclamos, el repartidor ya había marcado qué pasó con ese pedido. La respuesta estaba en un sistema que la oficina consulta a mano».

Eso ya apunta a una primera versión: mostrar ese dato al lado del reclamo. Los otros 6 van a seguir necesitando una pregunta o una llamada.

# Decidir

**C.** Si envía primero y se corta, al volver no figura como enviado: **sale dos veces**. Si anota primero y se corta, figura como enviado y **no sale nunca**. La base y WhatsApp no comparten una transacción, así que alguno de los dos riesgos queda.

Para un recordatorio elegiría enviar primero. Recibirlo dos veces molesta, y no recibirlo puede costar el turno. Elegiría anotar primero cuando repetir hace más daño que faltar, y sumaría una revisión de los que quedaron a mitad de camino. Si el servicio de mensajes acepta un identificador propio para descartar repetidos, usarlo reduce el problema.
