# Primera parte: tu código

1. Mirá las tablas en [esquema.py](../../../proyecto/comun/esquema.py).
2. Completá `guardar_pedidos` en `base/paso3_guardar.py` y corré `python3 probar.py 3`: una de las cuatro pruebas ya tiene que pasar. Es un buen lugar para cortar.
3. Completá `procesar` y volvé a correr las pruebas. Una de las cuatro pruebas corta la escritura en el medio y vuelve a procesar el aviso. Si falla solo esa, tus dos escrituras no están en la misma transacción.
4. Corré `python3 ver.py 3`, que importa todo dos veces y compara las tablas.

**Corte.** Con las cuatro pruebas en verde, podés seguir otro día.

# Segunda parte: rompelo a propósito

En `procesar`, sumá la visita siempre que el aviso sea «ausente», sin mirar si es nuevo. Escribí cuántas visitas esperás en la primera corrida y cuántas en la segunda. Corré `ver.py 3` y compará. Volvé a dejarlo bien.

# Tercera parte: con el resultado a la vista

**A.** En el paso 2 quedaron 6 pedidos con estado «ausente». Acá hay 7 visitas a pagar. ¿Sobra una? Buscá cuál es antes de contestar.

**B.** `ver.py 3` termina contando los 16 reclamos según el respaldo de su pedido. Usá ese dato para completar la frase del problema que reescribiste en el paso 1.

# Cuarta parte: decidir

**C.** Un consultorio ficticio manda recordatorios de turnos. El programa envía el mensaje por WhatsApp y después anota «enviado» en su base. A veces se corta entre las dos cosas. ¿Qué pasa al volver a correrlo? ¿Y si anota primero y envía después? Elegí un orden para este caso y decí cuándo elegirías el otro.
