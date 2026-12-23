# El código

```python
def espera(mensajes, tipo):
    formato = "%Y-%m-%d %H:%M"
    del_tipo = [m for m in mensajes if m["tipo"] == tipo]
    minutos = [(datetime.strptime(m["respondido"], formato) - datetime.strptime(m["recibido"], formato))
               / timedelta(minutes=1) for m in del_tipo if m["respondido"]]
    return (median(minutos) if minutos else None), len(del_tipo) - len(minutos)
```

`fecha_app` es igual a `fecha_planilla` con `"%m/%d/%Y"`. El archivo entero es [paso1_mirar.py](../../../proyecto/solucion/paso1_mirar.py). `strptime` ya lanza `ValueError` con una fecha imposible, y `median` falla con una lista vacía, por eso el `if`.

Separar el texto por `/` y armar un `date` también sirve, si el 30 de febrero sigue dando error. Acomodar una fecha inválida para que el programa siga es inventar un dato.

# Rompelo a propósito

Con `fecha_app` al revés, `ver.py 1` corre sin errores y muestra `10/05/2026 -> 2026-05-10`. El programa anda. Lo que avisa son las pruebas y tus ojos: una entrega de octubre quedó en mayo. Más adelante el daño sería otro, también en silencio: los avisos sin número de pedido se buscan por día y no encontrarían ninguno.

Quedate con la costumbre. Después de convertir un dato, mirá un valor convertido y preguntate si tiene sentido.

# Decidir

**A.** Todas las fechas de la planilla son `05/10`, `06/10` y así hasta `09/10`. Ninguna empieza con un número mayor que 12, así que la regla las lee como mes/día: 10 de mayo, 10 de junio. Se equivoca en las 63 filas y no avisa. La regla solo acierta cuando el dato no es ambiguo.

**B.** «Contestamos 4 de 6 pedidos, con una mediana de 25 minutos. Los otros 2 ya esperan hace más de 40.» Los dos que faltan van a quedar después del 40, sea cual sea su tiempo. Ordenados, el tercero es 30 y el cuarto es 40: la mediana de los seis es (30 + 40) ÷ 2 = **35 minutos**. Sí se puede saber, aunque nadie les haya contestado: los dos valores del medio ya están.

**C.** Una respuesta posible: «Esa semana, quien reclamó y tuvo respuesta esperó una mediana de 85 minutos. De 16 reclamos, uno quedó sin contestar. La mañana que miramos, la oficina cruzaba dos sistemas a mano. No sabemos en cuántos de estos 16 la respuesta ya estaba en uno de ellos». También vale marcar que es una sola semana o que no sabemos si alguien dejó de comprar. No vale nombrar una herramienta.
