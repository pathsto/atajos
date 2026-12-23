"""La única consulta que se expone. Esta la completás vos. / The only query exposed. This one is yours to fix."""

CAMPOS = ("pedido", "estado", "respaldo", "momento")


def buscar(con, pedido, cliente):
    """La situación de un pedido, con los cuatro CAMPOS y nada más, o None.

    Falta un límite: hoy contesta por cualquier pedido. Tiene que devolver None también cuando el
    pedido es de otro cliente. La tabla pedidos tiene una columna cliente.

    EN: An order's situation, with the four CAMPOS and nothing else, or None. One limit is missing:
    today it answers for any order. It must also return None when the order belongs to another
    customer. The pedidos table has a cliente (customer) column.
    """
    fila = con.execute(
        "SELECT s.pedido, s.estado, s.respaldo, s.momento FROM situacion s WHERE s.pedido = ?",
        (pedido,)).fetchone()
    return dict(fila) if fila else None
