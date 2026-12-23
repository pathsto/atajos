# El código

```python
def editar(con, borrador, texto):
    with con:
        con.execute("UPDATE borradores SET texto = ?, aprobado_por = NULL WHERE id = ?", (texto, borrador))

def enviar(con, borrador):
    with con:
        copiado = con.execute(
            "INSERT INTO enviados (borrador, texto, aprobado_por)"
            " SELECT id, texto, aprobado_por FROM borradores WHERE id = ? AND aprobado_por IS NOT NULL"
            " ON CONFLICT (borrador) DO NOTHING", (borrador,)).rowcount
        if copiado == 0 and not con.execute("SELECT 1 FROM enviados WHERE borrador = ?", (borrador,)).fetchone():
            raise SinAprobar(borrador)
```

`with con:` confirma cada cambio. Sin eso, el programa dice «Enviado» y al volver a abrirlo el envío no está.

La condición `aprobado_por IS NOT NULL` está en la misma instrucción que copia el texto. Leer primero el borrador, revisar la firma y después insertar también pasa las pruebas. El archivo completo es [paso4_aprobar.py](../../../proyecto/solucion/paso4_aprobar.py).

**Los dos incompletos.** M-08 pregunta a qué hora dejaron los bidones y el borrador contesta «figura entregado hoy», sin la hora. Falta «a las 11:30». M-09 dice que lo están consultando y no dice cuándo van a volver a escribir. Un texto posible: «Todavía no tenemos aviso del repartidor. Lo llamamos y te escribimos antes de las 18:30». Si prometés una hora, alguien tiene que cumplirla.

# Rompelo a propósito

El primer intento después de la edición sale. En `enviados` queda el texto con la frase agregada, «Mañana pasamos a la tarde», y la firma es de Olga, que nunca la leyó. Cuando Olga aprueba el texto nuevo ya es tarde: figura como enviado.

# Decidir

**A.** No. El aviso no trae número de pedido, y afirmar la entrega convierte una deducción en un hecho. «Figura una entrega a tu nombre hoy a las 11:20, sin número de pedido. ¿La recibiste?» dice lo mismo que saben los sistemas y consigue el dato que falta.

**B.** La firma era válida para ese texto y el texto dejó de ser cierto. La aprobación también dependía de la situación que Olga tenía a la vista.

Un control posible: guardar con la aprobación el evento o el estado que se mostró, compararlo con el actual justo antes de enviar y, si cambió, pedir otra aprobación. También sirve que las aprobaciones venzan a los pocos minutos. Es más simple y deja pasar los cambios que ocurran dentro de ese plazo.

Nuestro proyecto no lo resuelve. En `oficina.py` aprobar y enviar ocurren juntos, y la importación corre solo al abrir. Si Olga deja la pantalla abierta una hora, aprueba con datos viejos. Va a la lista de lo que falta.
