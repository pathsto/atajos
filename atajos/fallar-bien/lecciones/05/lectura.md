# Del permiso al error que vio el visitante

En el informe del 18 de noviembre de 2025, Cloudflare describe cómo un cambio de permisos en ClickHouse afectó a su red. Para leerlo como parte de una guardia, seguí el archivo que un sistema escribía y otro consumía. Así podés explicar por qué recibió un error alguien que jamás consultó esa base de datos.

## Qué informó Cloudflare

1. Una consulta buscaba columnas por nombre de tabla sin restringir la base de datos. Al ampliarse los permisos, empezaron a aparecer también columnas de otra base. En el resultado se repetían filas.
2. La consulta alimentaba un archivo de atributos usado para detectar bots. Al distribuirlo, el mismo problema llegó a muchos servidores. El archivo defectuoso tenía más de 200 atributos, por encima del límite del módulo.
3. En FL2, el programa que recibe y encamina las solicitudes, el error al cargar esos datos provocó una falla del programa. Visitantes recibieron errores HTTP de la familia 5xx. La empresa distingue ese efecto del que tuvo la versión anterior del programa.
4. Durante el cambio gradual se alternaron archivos válidos y defectuosos según la máquina que atendiera la consulta. Una recuperación pasajera podía desaparecer con el archivo siguiente.

La empresa cuenta que frenó la generación y distribución, introdujo un archivo que sabía que funcionaba y forzó el reinicio del programa central. Pensá qué habría pasado si solo reiniciaba mientras seguía llegando el archivo defectuoso.

## Reproducí el mecanismo con cuatro filas

En esta **simulación inventada**, el lector admite archivos de hasta tres atributos, inclusive. Cada fila visible produce un atributo. Solo corresponde usar la base P.

| Base | Tabla | Columna |
|---|---|---|
| P | T | a |
| P | T | b |
| Q | T | a |
| Q | T | b |

Al ver solo P, buscar T daba dos filas. Con acceso también a Q, la misma consulta da cuatro. Filtrar por P y T devuelve las dos esperadas. Las filas de Q pueden ser perfectamente válidas en Q.

## Dónde cortar la cadena

Probá una defensa adicional en papel. El lector conserva la última versión válida si la candidata supera tres atributos y avisa del rechazo. Empezá sin archivo activo. Pasale archivos de tamaños 2, 4 y 3 en ese orden. Antes de seguir, anotá qué tamaño queda activo después de cada envío.

| Atributos recibidos | Decisión | Atributos activos |
|---|---|---:|
| 2 | Aceptar el primer archivo porque está por debajo del límite | 2 |
| 4 | Rechazar el archivo y conservar el anterior | 2 |
| 3 | Aceptar el reemplazo porque el límite incluye la igualdad | 3 |

La secuencia activa es **2, 2 y 3**. El último envío demuestra que el lector puede volver a actualizarse después de un rechazo.

¿Alcanza el límite? Quitá la última fila de Q. Ahora pasan tres atributos y uno sigue siendo ajeno. El filtro de origen y el límite cubren fallas distintas. Esta prueba es una propuesta para el ejercicio. El informe por sí solo no demuestra que Cloudflare haya adoptado esta solución.
