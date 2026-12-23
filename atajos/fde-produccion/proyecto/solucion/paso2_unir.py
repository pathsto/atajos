"""Paso 2. Unir los dos sistemas sin inventar. / Step 2. Join both systems without making things up."""


def sin_repetir(filas, clave):
    """Dejá una fila por cada valor de clave, en el orden en que aparecieron.
    Si dos filas comparten la clave y difieren en algo, lanzá ValueError: no son una copia y
    alguien tiene que mirarlas.

    EN: Keep one row for each value of clave (the key), in order of appearance. If two rows share
    the key and differ in anything, raise ValueError: they aren't copies and someone must look.
    """
    vistas = {}
    for fila in filas:
        anterior = vistas.setdefault(fila[clave], fila)
        if anterior != fila:
            raise ValueError(f"{fila[clave]} aparece con datos distintos / appears with different data")
    return list(vistas.values())


def unir(pedidos, avisos):
    """Una situación por pedido, en el orden de pedidos. Los avisos ya vienen sin repetir.
    Cada una es un dict con: pedido, estado, respaldo, momento, evento.

    1. Aviso con número de pedido: respaldo «confirmado». Si hay varios, vale el de momento más
       reciente, no el último de la lista. estado, momento y evento salen de ese aviso.
    2. Aviso sin número (en estos datos siempre es una entrega): puede ser de cualquier pedido del
       mismo cliente y el mismo día que no tenga ya una entrega confirmada.
         - Un solo pedido posible: respaldo «inferido», con los datos de ese aviso.
         - Varios: todos esos pedidos quedan «sin resolver», con estado «por confirmar».
    3. Pedido sin ningún aviso: respaldo «sin resolver», estado «sin aviso».
    En «sin resolver», momento y evento van en None.
    En estos datos nunca hay dos avisos sin número para el mismo cliente y día.

    EN: One situation per order, in the order of pedidos. Notices come already deduplicated.
    Each is a dict with pedido, estado (status), respaldo (backing), momento (time), evento.
    1. Notice with an order number: backing "confirmado". If there are several, the one with the
       latest momento counts, not the last in the list.
    2. Notice without a number (always a delivery in this data): it may belong to any order from the
       same customer and day without a confirmed delivery. One candidate: backing "inferido", with
       that notice's data. Several: all of them are "sin resolver", with status "por confirmar".
    3. Order with no notice: backing "sin resolver", status "sin aviso".
    In "sin resolver", momento and evento are None. In this data there are never two notices without
    a number for the same customer and day.
    """
    situaciones = {}
    for p in pedidos:
        propios = [a for a in avisos if a["pedido"] == p["pedido"]]
        if propios:
            a = max(propios, key=lambda a: a["momento"])
            s = {"estado": a["estado"], "respaldo": "confirmado", "momento": a["momento"], "evento": a["evento"]}
        else:
            s = {"estado": "sin aviso", "respaldo": "sin resolver", "momento": None, "evento": None}
        situaciones[p["pedido"]] = {"pedido": p["pedido"], **s}

    for a in avisos:
        if a["pedido"]:
            continue
        posibles = [p["pedido"] for p in pedidos
                    if p["cliente"] == a["cliente"] and p["fecha"] == a["momento"][:10]
                    and situaciones[p["pedido"]]["estado"] != "entregado"]
        for n in posibles:
            if len(posibles) == 1:
                situaciones[n].update(estado=a["estado"], respaldo="inferido",
                                      momento=a["momento"], evento=a["evento"])
            else:
                situaciones[n].update(estado="por confirmar", respaldo="sin resolver", momento=None, evento=None)
    return list(situaciones.values())
