# El último reparto

Una cooperativa ficticia ofrece seguimiento de entregas. Su objetivo mensual exige que al menos el 99,8 % de las consultas válidas devuelvan el estado correcto. El contrato descuenta 100 pesos de una factura de 900 si el indicador baja del 99,7 %. La cooperativa pausa cambios ordinarios cuando no queda presupuesto. Las reparaciones urgentes verificadas están exceptuadas.

El mes cerró con 5.000 consultas válidas. Antes del incidente hubo 3 respuestas incorrectas. Durante el incidente hubo 8 consultas sin respuesta y 2 con estado equivocado. Todas las demás fueron correctas. Estos grupos son disjuntos.

| Hora | Registro |
|---|---|
| 16:00 | Ambas sedes instalan el catálogo R4 sin la zona Z. El importador solo comprueba que el archivo se pueda abrir |
| 16:02 | El emisor simulado registra un vale por 25 para el envío E7 con clave H7. Se pierde la respuesta |
| 16:04 | Se repite el mismo pedido con H7 y se recibe el vale W1 |
| 16:09 | Ambas sedes recuperan R3 y vuelven a mostrar estados correctos |

El emisor conserva las claves durante todo el caso y devuelve el vale registrado cuando se repite la misma solicitud. El mes cierra justo después de la recuperación. Están esperando un cambio de logotipo y una reparación urgente del importador aún sin probar.

Escribí el parte de cierre. Incluí el saldo, la factura, la decisión sobre cada cambio al cierre, el efecto sobre E7 y una explicación del incidente. Dejá una prueba reproducible con condiciones para frenarla y para aceptar la reparación.
