# Las tres pruebas que no prueban

**La 2.** Guardar en dos transacciones también deja todo igual en la segunda corrida: si no se corta nada, las dos opciones dan lo mismo. *Serviría* cortar el programa entre una escritura y la otra. Es lo que hace `test_un_corte_en_el_medio_no_pierde_la_visita`: con dos transacciones, la visita se pierde.

**La 3.** Ese resultado favorece a la opción descartada. *Serviría* mostrar M-40: v2 dice que llegó un pedido sin ningún aviso, y la regla, escrita antes, no admite fallas graves.

**La 4.** Una lista de prohibidos que saque nombre, teléfono y texto tampoco deja nombres ni teléfonos hoy. La diferencia aparece cuando alguien agrega un campo. *Serviría* pasarle a `linea_de_registro` un campo que nadie previó, como hace `test_un_campo_que_nadie_previo_no_pasa`.

La 1 sirve porque, si se conservara la firma, el mensaje saldría con la frase agregada. La 5 compara las dos opciones y muestra dónde cambia el resultado.

# Unas instrucciones posibles

> **Qué es.** Un programa de práctica para la oficina de una sodería ficticia. Los clientes, los pedidos y las respuestas son inventados. No envía nada: anota en una base.
>
> **Antes.** Hace falta Python 3.11 o más nuevo. En la terminal, `python3 --version` tiene que mostrar 3.11 o un número mayor.
>
> **1.** Abrí la terminal en esta carpeta, la que tiene `oficina.py`.
>
> **2.** Corré `python3 probar.py`. La última línea dice `OK`.
>
> **3.** Corré `python3 oficina.py --persona "Tu nombre"`. Aparece el reclamo M-02 con su estado y un borrador.
>
> **4.** Compará la hora del borrador con la del estado. Si coinciden, escribí `a` y Enter. Dice «Enviado. Aprobó» y tu nombre.
>
> **5.** Escribí `q` y Enter para salir. Dice «Enviados en total: 1».
>
> **Para empezar de cero:** `python3 oficina.py --reiniciar`.

Trabas que suelen aparecer: la terminal está abierta en otra carpeta; falta `--persona`; `probar.py` dice que hay pruebas esperando código, porque se copió una `base/` sin completar; o la oficina no muestra M-02, porque ya se había enviado en esa copia.

# Una decisión posible

| Decisión | Opción descartada | Prueba que la descartó |
|---|---|---|
| Un caso sin respuesta cuenta como falla | Saltearlo | Con tres casos y una sola respuesta, `evaluar` da 1 de 3. Salteando, da 1 de 1. `ver.py 5` no servía: ahí todos tienen respuesta |

Las tuyas pueden ser otras. Revisá si alguien podría defender la opción que descartaste. «Que funcione» contra «que no funcione» no es una decisión.

# Una demostración posible

«Olga todavía no firmó este borrador y alguien aprieta enviar. ¿Qué debería pasar?». Corrés `ver.py 4` y leen juntos la primera línea `FRENADO`. Después siguen hasta «salió», con la firma puesta.

Si te preguntan «¿ya lo podemos prender el lunes?», una respuesta posible es: «Para ver el estado al lado de cada reclamo, podemos empezar con una zona. Las respuestas las escribimos nosotros: con un modelo de verdad no lo probé. Haría falta correr la eval con ese modelo y que alguien de ustedes se haga cargo».
