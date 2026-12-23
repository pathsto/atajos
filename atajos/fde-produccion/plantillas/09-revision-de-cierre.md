# Revisión al cierre

**Cuándo:** etapa de entregar y operar, cuando ya hay uso real.
**No la uses** para buscar a quién culpar ni para vender la etapa siguiente: si la charla va hacia ahí, cortala y seguí otro día.

Hacela con el cliente, una o varias semanas después de la entrega, cuando ya hay uso real para mirar.

```markdown
# Cierre · <proyecto> · <fecha> · <quiénes>

**El número:** buscábamos <…> · obtuvimos <…> · medido <cómo y cuándo>
**Qué no podemos afirmar:** <otras causas posibles, muestra chica>
**El límite:** ¿se cruzó alguna vez? <qué pasó y a quién afectó>

| | Estimado | Real | Por qué cambió |
|---|---|---|---|
| Horas | | | |
| Fecha | | | |

**Qué usan de verdad y qué no:** <…>
**Una decisión que repetiríamos / una que cambiaríamos:** <…>

| Lo que queda por hacer | Quién | Para cuándo |
|---|---|---|

**Decisión:** <sigue así / se cambia / se apaga>
**Accesos y datos nuestros:** <quitados y borrados el …, comprobado por …>
```

## Ejemplo completo

Caso ficticio: el taller de electrodomésticos.

**Cierre · Estado de las reparaciones · viernes 9 de abril de 2027 · Elvira, Nora, Tomás y nosotros**

**El número:** buscábamos 9 llamadas por estado por día o menos. Obtuvimos 9, promedio del lunes 5 al viernes 9 de abril (12, 8, 7, 10 y 8). Antes eran 18, medidas igual del 8 al 12 de marzo.

**Qué no podemos afirmar:** que toda la baja se deba a esto. No contamos cuántos aparatos había en el taller cada semana, y con menos aparatos habría menos llamadas.

**El límite:** ningún mensaje dijo «listo» sin una prueba anotada. Sí hubo uno enviado al teléfono viejo de una clienta. Tomás la llamó ese día.

| | Estimado | Real | Por qué cambió |
|---|---|---|---|
| Horas | 36 | 48 | El modo para copiar a mano y una segunda prueba |
| Fecha | Lunes 15 | Viernes 19 | La cuenta de mensajes llegó el 18 |

**Qué usan de verdad y qué no:** Tomás usa la pantalla todo el día. Dos de cinco técnicos siguen dejando notas de una palabra.

**Repetiríamos:** medir una semana antes de cambiar algo. **Cambiaríamos:** pedir la cuenta de mensajes el primer día.

| Lo que queda por hacer | Quién | Para cuándo |
|---|---|---|
| Mostrar el teléfono completo antes de aprobar | Nosotros, hoy | 9 de abril |
| Contar aparatos en el taller cada lunes | Nora | Desde el 12 de abril |

**Decisión:** sigue así. El contestador con IA no se hace por ahora: nadie lo volvió a pedir.

**Accesos y datos nuestros:** quitados y borrados el 9 de abril al terminar el arreglo, comprobado por Nora.

*Fuente: revisar sin buscar culpables es la idea central de [Postmortem Culture](https://sre.google/workbook/postmortem-culture/), del cuaderno de SRE de Google. La plantilla es propia.*
