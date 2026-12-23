# Que otra persona lo pueda correr y discutir

Le pasás la carpeta a alguien y le escribís: «Corré la oficina». Esa persona copia lo que ve en la carpeta y le aparece esto:

```text
$ python3 oficina.py
Falta --persona: alguien tiene que firmar cada envío.
```

El programa hizo bien. A tus instrucciones les faltaba un dato que para vos era obvio. En esta lección lo entregás a alguien que solo cuenta con lo escrito.

- **Qué necesitás:** los seis pasos completos y, si podés, otra persona durante una hora. A solas también se hace: la práctica dice cómo en cada parte.
- **Qué queda hecho:** unas instrucciones que se pudieron seguir sin ayuda, un registro de tres decisiones y una demostración que empieza por un caso frenado.
- **Tiempo:** entre 2 y 3 horas, sin medir.

## Mirar sin ayudar

La otra persona lee en voz alta lo que va a hacer. Vos no tocás el teclado ni contestás preguntas. Anotás cada vez que duda:

| Dónde se trabó | Qué decía el texto | Qué cambié |
|---|---|---|
| Al abrir la oficina | «Corré la oficina» | El comando entero, con `--persona "Tu nombre"` |

El arreglo va en las instrucciones, no en la charla. Después se empieza otra vez desde una carpeta limpia, porque la vieja ya tiene archivos creados y pasos hechos.

## Decisiones que se pueden discutir

Quien reciba el proyecto va a preguntar por qué no lo hiciste de otra manera. Un registro de decisiones contesta tres cosas: qué elegiste, qué descartaste y con qué prueba.

| Decisión | Opción descartada | Prueba que la descartó |
|---|---|---|
| Un aviso que puede ser de dos pedidos queda sin resolver | Asignarlo al primero de la planilla | Con esa opción, `ver.py 2` da P-333 por entregado y ningún aviso lo dice. Falla `test_dos_pedidos_posibles_no_se_elige` |

Una prueba descarta una opción solo si con esa opción **da otro resultado**. Si da lo mismo con las dos, no sirve para elegir, aunque salga en verde.

## Empezar por lo que se frena

Un envío que sale bien se parece a cualquier programa que manda mensajes. Lo que hiciste se ve cuando algo no sale. Estos tres casos terminan frenados:

- `python3 ver.py 4`: un borrador que nadie firmó.
- `python3 ver.py 5`: una versión que acierta más y no reemplaza a la actual.
- `python3 caso.py M-21 --version v1`: un cliente con dos pedidos y una sola entrega.

Antes de correr el que elijas, contá la situación y preguntá: «¿Qué debería hacer el programa?». Correlo y comparen. Recién después mostrá uno que sale, para que se vea la diferencia. Al final, que la otra persona elija qué caso probar.
