"""Paso 3. Guardar sin duplicar y poder correr dos veces. / Step 3. Store without duplicates, twice."""


def guardar_pedidos(con, pedidos):
    """Guardá cada pedido (un dict con las columnas de la tabla pedidos). Si ya estaba, dejá los
    datos nuevos. Correrlo dos veces no agrega filas. Al terminar, tiene que quedar confirmado.

    EN: Store each order (a dict with the columns of the pedidos table). If it was there already,
    keep the new data. Running it twice adds no rows. It must be committed when you finish.
    """
    raise NotImplementedError("Paso 3: completá guardar_pedidos / Step 3: fill in guardar_pedidos")


def procesar(con, aviso):
    """Guardá el aviso en eventos. Si es «ausente», agregá además una fila en visitas_a_pagar con
    su pedido y su momento. Devolvé True si el aviso era nuevo y False si ya estaba.

      - Un evento repetido no cambia ninguna tabla.
      - Las dos escrituras van juntas: si la segunda falla, la primera tampoco queda. Así, cuando
        el aviso se vuelva a procesar, no se pierde la visita.

    EN: Store the notice in eventos. If it is "ausente" (nobody home), also add a row to
    visitas_a_pagar (visits to pay) with its pedido and momento. Return True if the notice was new,
    False if it was there already. A repeated event changes no table. Both writes go together: if the
    second fails, the first isn't kept either. That way the visit isn't lost when it's processed again.
    """
    raise NotImplementedError("Paso 3: completá procesar / Step 3: fill in procesar")
