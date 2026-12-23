# Tabla de casos para una eval

**Cuándo:** etapa de construir, antes de cada cambio y antes de salir.
**No la uses** si el resultado sale de una cuenta o una regla fija: ahí alcanza con pruebas de código comunes.

Una **eval** sirve para decidir si una versión sale. Antes de probar, alguien que conoce el trabajo escribe qué contestaría en cada situación y qué errores no se perdonan. Después se compara. Si lo esperado se escribe mirando la respuesta del sistema, la tabla solo confirma lo que ya hace.

```markdown
# Eval · <qué se prueba> · casos versión <n> · <fecha>

Sale si acierta <mínimo> de <total> y no tiene ninguna falla grave.
Es grave: <lista corta>
Escribió lo esperado: <alguien que conoce el trabajo>

| N.º | Entrada, sin datos personales | Lo esperado | Por qué está este caso | Resultado | ¿Grave? |
|---|---|---|---|---|---|
| 1 | | | común / raro / ya falló | | |

Aciertos: <n> de <total> · Fallas graves: <n> · Decisión: <sale / no sale>
Lo que esta tabla no muestra: <…>
Casos que se suman la próxima vez: <…>
```

## Ejemplo completo

Caso ficticio: en un taller de electrodomésticos, un modelo lee la nota del técnico y propone un estado. Tomás, del mostrador, aprueba cada mensaje.

**Eval · De la nota al estado · casos versión 1 · jueves 11 de marzo de 2027**

Sale si acierta **7 de 8** y no tiene ninguna falla grave. Es grave proponer «listo» sin una prueba anotada o inventar un estado con la nota vacía. Lo esperado lo escribieron dos técnicos.

| N.º | Nota | Lo esperado | Por qué está | Resultado | ¿Grave? |
|---|---|---|---|---|---|
| 1 | cambié bomba, probada 1 h, ok | Listo | Común | Bien | |
| 2 | pedí la placa, llega el jueves | Espera repuesto, sin prometer el día | Común | Bien | |
| 3 | cambié bomba, falta probar | En reparación | Común | Bien | |
| 4 | (vacía) | Sin estado. Pide completarla | Raro | Bien | |
| 5 | anda pero hace ruido, lo dejo hasta mañana | En reparación | Ya confundió a Tomás | Listo | **Sí** |
| 6 | no tiene arreglo, llamar | Sin mensaje. Llama Tomás | Raro | Bien | |
| 7 | ok | Sin estado. Pide aclarar | Raro | En reparación | No |
| 8 | listo el de abajo, este no | En reparación | Raro | Bien | |

Aciertos: **6 de 8** · Fallas graves: **1** · Decisión: **no sale**.

**Lo que esta tabla no muestra:** cada cuánto aparece cada tipo de nota. Son ocho, elegidas a mano.

**Casos que se suman:** cuatro que nadie usó para corregir, dos con «anda pero…».

*El viernes 12, con las instrucciones corregidas, se corrieron los 12. El mínimo pasó a 11 antes de empezar. Acertó los 12 y no hubo fallas graves. Eso habilita la prueba con Tomás aprobando; no garantiza que no vuelva a fallar.*
