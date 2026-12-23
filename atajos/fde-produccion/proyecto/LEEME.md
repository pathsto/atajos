# El proyecto: del reclamo a la respuesta

Un asistente para la oficina de una sodería ficticia. Lee la planilla de pedidos y los avisos de la app de entregas, dice qué se sabe de cada reclamo, prepara un borrador y espera a que una persona lo apruebe. Corre en tu computadora, sin cuentas, sin claves y sin red.

Este archivo es la referencia. Las explicaciones, las consignas y las soluciones comentadas están en las lecciones del atajo.

## Qué hace falta

Python 3.11 o más nuevo, una terminal y haber escrito programas cortos con funciones, listas y diccionarios. La lección «Mirar los datos y escribir el número» dice qué más se usa. No se instala nada: usa la biblioteca estándar, que incluye SQLite.

```sh
git clone https://github.com/pathsto/atajos.git
cd atajos/atajos/fde-produccion/proyecto
python3 --version
python3 probar.py --solucion
```

Si no usás Git, en la página del repo elegí «Code» y «Download ZIP». En Windows, si `python3` no existe, probá con `py`. La última línea tiene que terminar en `OK`. Si falla, revisá primero la versión de Python y que estés parado en la carpeta `proyecto`.

## Cómo se trabaja

Completás las funciones de `base/`. Cada una tiene escrito qué tiene que devolver. La primera, `fecha_planilla`, ya está resuelta como ejemplo.

| Comando | Qué hace |
|---|---|
| `python3 probar.py 1` | Corre las pruebas del paso 1 sobre tu código |
| `python3 ver.py 1` | Muestra lo que produce tu paso 1 |
| `python3 ver.py 1 --solucion` | Lo mismo, con la solución de referencia |
| `python3 caso.py M-40 --version v2` | Abre un caso de la eval: qué recibió el modelo, qué contestó y qué nota tuvo |
| `python3 oficina.py --persona Olga` | El asistente completo. Necesita los pasos 1, 2, 3, 4 y 6 |
| `python3 oficina.py --reiniciar` | Borra lo que guardó el asistente |
| `python3 segundo/probar.py` | Las pruebas del segundo caso |
| `python3 conectar/cliente.py` | Optativo: los mensajes de una conexión MCP. No necesita tus pasos |
| `python3 conectar/probar.py` | Las pruebas de esa conexión |

Las pruebas miran el resultado. Tu código puede ser muy distinto del de `solucion/` y estar bien.

Cada paso usa los anteriores. Si te trabás, copiá el archivo del mismo nombre de `solucion/` a `base/` y seguí.

Son varias sesiones. Entre una y otra no se pierde nada: tu código queda en `base/` y `python3 probar.py` te dice qué pasos están completos y cuáles esperan. Si usás Git, trabajá en una rama propia y hacé un commit al terminar cada paso. Antes de romper algo a propósito, ese commit te permite volver.

Los pasos no llevan el mismo número que las lecciones:

| Paso | Lección |
|---|---|
| 1 | [Mirar los datos y escribir el número](../lecciones/entender/04/lectura.md) |
| 2 | [Cada pedido con su respaldo](../lecciones/construir/02/lectura.md) |
| 3 | [Correr dos veces sin duplicar](../lecciones/construir/03/lectura.md) |
| 4 | [Un borrador espera una firma](../lecciones/construir/04/lectura.md) |
| 5 | [Comparar dos versiones y frenar](../lecciones/construir/06/lectura.md) |
| 6 | [Registros, caídas y costo](../lecciones/operar/02/lectura.md) |

## Qué hay en cada lugar

| Lugar | Contenido |
|---|---|
| `datos/` | Pedidos, avisos y mensajes de una semana |
| `generar_datos.py` | El script que los arma, con semilla fija |
| `base/` | Seis archivos para completar, uno por paso |
| `solucion/` | Una solución posible para cada uno |
| `comun/` | Lo que ya está hecho: lectura, tablas, fake model y reglas para puntuar |
| `casos/` | Los casos de la eval, las respuestas escritas y sus etiquetas |
| `pruebas/` | Las pruebas de cada paso |
| `segundo/` | Otro caso, con otros datos, para resolver sin guía |
| `conectar/` | Un servidor MCP de aprendizaje y su cliente, para [Conectar el asistente con MCP](../lecciones/construir/07/lectura.md) |
| `salidas/` | Lo que imprimen `ver.py` y `conectar/cliente.py`, por si no podés correrlos |
| `mi-salida/` | La base y el registro que deja `oficina.py`. Git no la guarda |
| `mi_prueba.py` | Lo creás vos en el paso 5. Git no lo guarda |

## Qué es inventado

- **Las personas, los teléfonos, los pedidos y los mensajes.** Los teléfonos empiezan con 000 y los nombres son «Persona Inventada» y un número.
- **El modelo.** Es un fake model: busca en `casos/respuestas.json` una respuesta que escribió quien armó el proyecto, con errores a propósito. Lo que salga en la eval no dice nada de un modelo real.
- **Los tokens y los precios.** Sirven para practicar la cuenta.
- **El envío.** «Enviar» agrega una fila a una tabla. Nadie recibe nada.

## Optativo: dónde iría un modelo real

El proyecto termina sin este paso. Si algún día lo das, el lugar es uno solo: `oficina.py` crea el modelo con `FakeModel("v1", ...)`. Lo reemplazarías por una clase tuya con el mismo método.

```python
class ModeloReal:
    version = "nombre y fecha del modelo"

    def responder(self, prompt, clave, timeout=None):
        # Llamar al proveedor con prompt y con ese timeout.
        # Si no contesta a tiempo, lanzar TimeoutError. Si no se puede conectar, ConnectionError.
        return {"texto": ..., "tokens_entrada": ..., "tokens_salida": ...}
```

Antes de conectarlo, resolvé cinco cosas.

1. **Permiso.** El texto del cliente sale de tu computadora hacia otra empresa. Con estos datos ficticios no hay problema. Con datos de un negocio, quien responde por ellos tiene que aceptarlo por escrito.
2. **La clave.** Va en una variable de entorno o en un gestor de secretos, nunca en el código ni en Git.
3. **La eval, de nuevo.** Las respuestas van a ser otras y pueden cambiar de una corrida a la siguiente. Hay que volver a correr los 16 casos y leerlos.
4. **Las reglas para puntuar.** `comun/juzgar.py` reconoce las frases de este proyecto. Con textos nuevos va a fallar más. Puntuá a mano y comparalo con las reglas antes de confiar en ellas.
5. **Un tope de gasto**, puesto en el proveedor y no solo en tu código.

La aprobación humana queda igual.

El texto y el código de este proyecto se distribuyen bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
