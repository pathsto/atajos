# El borrador no sale solo

- **Qué necesitás:** los pasos 1, 2 y 3 completos, y haber usado alguna vez `INSERT`, `SELECT` y `UPDATE` en SQL.
- **Qué queda hecho:** `paso4_aprobar.py` con sus pruebas en verde y cuatro reclamos atendidos por vos.
- **Tiempo:** entre 60 y 90 minutos, sin medir.

Un cliente escribió: «No llegó nada». La oficina abre el asistente y ve esto:

```text
M-17 · P-320 · ausente, confirmado · 2026-10-06 10:40
  El repartidor pasó hoy a las 10:40 y anotó que no había nadie. ¿Cuándo te queda bien que vuelva?
```

La primera línea viene de tus tres pasos anteriores. La segunda la redactó el modelo. Entre ese texto y el cliente tiene que haber una persona que lo lea.

## Acá no hay ningún modelo

El proyecto usa un **fake model**: un objeto con la misma forma que un modelo, que devuelve respuestas ya escritas. Las escribió quien armó el proyecto, con errores a propósito. Sirve para construir y probar todo lo que va alrededor, gratis y con el mismo resultado cada vez. No sirve para saber si un modelo real redacta bien.

El código que lo llama arma un prompt con la situación del pedido y el mensaje del cliente. Podés verlo en [asistente.py](../../../proyecto/comun/asistente.py). El fake model lo ignora. Uno real lo leería.

## Qué se aprueba

Se aprueba un texto, no un reclamo ni un turno de trabajo. Si después de la firma alguien agrega una frase, esa frase no la leyó nadie. La aprobación anterior se cae y hace falta otra.

```text
  enviar -> FRENADO: nadie lo aprobó
  Olga aprueba
  alguien agrega una frase
  enviar -> FRENADO: nadie lo aprobó
  Olga aprueba el texto nuevo
  enviar -> salió
  enviar -> ya estaba enviado
  mensajes en enviados: 1
```

## Dónde vive el freno

Podrías escribirle al modelo «no envíes nada sin aprobación». Sería un pedido, y un modelo puede no cumplirlo. Acá el modelo solo devuelve texto: no tiene ninguna función para enviar. La única que envía es `enviar`, y revisa la firma en la base antes de escribir.

Que haya una firma no prueba que alguien haya leído. Si la oficina aprueba 200 seguidas sin mirar, el freno está y no sirve. Ayuda mostrar el estado y el respaldo al lado del texto, para que se puedan comparar de un vistazo.
