# El código

La parte que decide está al final de [paso2_unir.py](../../../proyecto/solucion/paso2_unir.py):

```python
posibles = [p["pedido"] for p in pedidos
            if p["cliente"] == a["cliente"] and p["fecha"] == a["momento"][:10]
            and situaciones[p["pedido"]]["estado"] != "entregado"]
for n in posibles:
    if len(posibles) == 1:
        situaciones[n].update(estado=a["estado"], respaldo="inferido", momento=a["momento"], evento=a["evento"])
    else:
        situaciones[n].update(estado="por confirmar", respaldo="sin resolver", momento=None, evento=None)
```

Antes de esto ya se aplicaron todos los avisos con número. El orden importa: un aviso confirmado que está más abajo en el archivo puede dejar un solo pedido posible.

Con los datos de la semana sale esto:

```text
PEDIDOS SEGÚN SU RESPALDO
  confirmado    ausente          6
  confirmado    entregado       46
  inferido      entregado        1
  sin resolver  por confirmar    2
  sin resolver  sin aviso        5
```

Son 52 confirmados y 8 para mirar. El inferido es P-323. Quien lo use tiene que saber que la oficina también pudo olvidarse de cargar otro pedido, y que eso los datos no lo descartan.

La solución elige el momento más reciente. Si dos avisos distintos del mismo pedido tuvieran la misma hora, elegiría uno sin avisar. En estos datos no pasa. En un sistema real, ese empate se consulta en el sistema de origen.

# Rompelo a propósito

«Ausente» pasa de 6 a 7 y «entregado» de 46 a 45. El total sigue en 60, así que un control de cantidades no lo encuentra. Es P-341, de C-19, que esa tarde preguntó: «A la mañana no me encontraron. ¿Volvieron?». Le habrías dicho que no, con el pedido ya entregado.

# Decidir

**A.** Los confirmados ese día son P-325, 326, 328, 329, 330, 331, 332 y 335: 3 + 4 + 2 + 3 + 3 + 2 + 4 + 3 = 24 bidones. El aviso sin número suma P-333, de 4, o P-334, de 2. El total va de **26 a 28**. Sumar los dos daría 30 y contaría una entrega que nadie avisó. P-327 y P-336 no tienen aviso, así que quedan afuera de «según los avisos» y se nombran aparte: son 6 bidones que no sabemos si llegaron.

**B.** A C-19: «Figura una entrega hoy a las 11:00 y tenés dos pedidos, uno de 4 bidones y otro de 2. ¿Cuántos te dejaron?». La respuesta dice cuál de los dos fue. También le preguntaría al repartidor. A C-15: «Tu pedido es para hoy y no tenemos aviso del repartidor. Lo llamamos y te escribimos antes de las 18:30». Que falte el aviso no prueba que el pedido no haya llegado.

**C.** L-1, confirmado. L-2 y L-3, sin resolver: B-2 puede ser de cualquiera de los dos.

**D.** L-3 pasa a confirmado. Para B-2 queda un solo libro posible, así que L-2 pasa a **inferido**. Nadie tocó L-2 y su respaldo mejoró, porque la unión se rehace con todos los avisos. Si a la mañana los dos se hubieran guardado como devueltos, el resultado habría sido el mismo, por casualidad. Con B-3 perdido, L-3 podría seguir en la casa de la socia y nadie lo buscaría.

**E.** «Registramos la devolución de L-1 y de otro libro que no quedó identificado. Estamos viendo cuál es. ¿Devolviste L-2, L-3 o los dos?»
