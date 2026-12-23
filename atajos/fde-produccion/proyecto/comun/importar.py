"""Junta los pasos 1, 2 y 3: de los archivos a las tablas. / Steps 1, 2 and 3: from files to tables."""

from comun.datos import avisos_normalizados, pedidos_normalizados


def importar(con, paso1, paso2, paso3):
    pedidos = paso2.sin_repetir(pedidos_normalizados(paso1), "pedido")
    paso3.guardar_pedidos(con, pedidos)
    nuevos = repetidos = 0
    for aviso in avisos_normalizados(paso1):
        if paso3.procesar(con, aviso):
            nuevos += 1
        else:
            repetidos += 1
    avisos = [dict(f) for f in con.execute("SELECT * FROM eventos")]
    with con:
        con.execute("DELETE FROM situacion")
        con.executemany("INSERT INTO situacion VALUES (:pedido, :estado, :respaldo, :momento, :evento)",
                        paso2.unir(pedidos, avisos))
    return {"nuevos": nuevos, "repetidos": repetidos}
