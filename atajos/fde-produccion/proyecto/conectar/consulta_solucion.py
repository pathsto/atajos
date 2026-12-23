"""Una solución posible de consulta.py. / One possible solution for consulta.py."""

CAMPOS = ("pedido", "estado", "respaldo", "momento")


def buscar(con, pedido, cliente):
    fila = con.execute(
        "SELECT s.pedido, s.estado, s.respaldo, s.momento FROM pedidos p JOIN situacion s USING (pedido)"
        " WHERE s.pedido = ? AND p.cliente = ?", (pedido, cliente)).fetchone()
    return dict(fila) if fila else None
