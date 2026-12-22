El 18 de noviembre de 2025, un cambio de permisos en una base de datos terminó afectando el tráfico web que pasaba por Cloudflare. ¿Qué conectaba los permisos con las páginas que la gente intentaba abrir?

Leé esta reconstrucción basada en el informe público de la empresa. Buscá un punto donde se podría haber cortado la cadena.

## El recorrido del archivo {ejemplo}

Una consulta de ClickHouse buscaba información sobre columnas sin filtrar por base de datos. Al ampliarse los permisos, pudo ver columnas de más de una base. Aparecieron filas repetidas.

Con ese resultado se generaba un archivo de atributos para detectar bots. El archivo se distribuyó por la red y traía más atributos de los que admitía el módulo. En FL2, el proxy que recibe y encamina solicitudes, el error provocó un fallo del programa. Los visitantes recibieron errores del servidor.

## Recuperar y prevenir

Cloudflare cuenta que detuvo la generación y distribución, puso en circulación un archivo que sabía que funcionaba y reinició el proxy.

Ahora probá otra idea en papel. Si el distribuidor rechazara archivos que superan el límite y conservara el anterior, ¿qué eslabón se cortaría? Esa es una propuesta para evaluar. Haría falta evidencia para afirmar que ya está implementada.

## Para llevarte {llevarte}

==Seguí el dato desde el cambio inicial hasta el daño visible.== Distinguí lo que la empresa dice que hizo de lo que vos proponés probar.
