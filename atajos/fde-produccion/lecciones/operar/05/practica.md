# Un registro con tres pruebas que no prueban

Alguien terminó el proyecto y anotó cinco decisiones. Todas son buenas y todas las pruebas se corrieron de verdad. En **tres**, la prueba no descarta la otra opción. Encontralas y escribí cuál serviría.

| | Decisión | Opción descartada | Prueba que anotó |
|---|---|---|---|
| 1 | Editar un borrador le saca la firma | Conservarla aunque el texto cambie | En `ver.py 4`, después de agregar una frase, el envío queda frenado |
| 2 | El evento y la visita se guardan en una sola transacción | Guardarlos en dos | Corrí `ver.py 3`: la segunda corrida deja todo igual |
| 3 | La oficina sigue con v1 | Pasar a v2 | En `ver.py 5`, v1 acierta 11 de 16 y v2, 15 |
| 4 | El registro tiene una lista de campos permitidos | Una lista de campos prohibidos | Busqué nombres y teléfonos en `registro.jsonl` y no había |
| 5 | De dos avisos del mismo pedido vale el más reciente | El último de la lista | Corrí `ver.py 2` con las dos. Con la otra, los «entregado» bajan de 46 a 45: P-341 figura ausente aunque se entregó a las 15:30 |

**Corte.** Con las tres corregidas, podés seguir otro día.

# Entregalo

1. Copiá la carpeta `proyecto` a otro lugar y borrá `mi-salida/` de la copia, si está.
2. En la copia, escribí `ENTREGA.md`: qué hay que tener instalado, qué comandos correr y en qué orden, qué se tiene que ver después de cada uno, y qué es inventado. Que termine con un reclamo atendido en la oficina, con tu código.
3. Dásela a alguien y mirá sin ayudar. Si estás a solas, esperá un día, hacé otra copia y seguí el texto al pie de la letra, sin usar nada que recuerdes.
4. Completá la tabla de trabas de la lectura y corregí `ENTREGA.md`.
5. Repetí desde otra carpeta limpia. Terminás cuando se llega al final sin preguntarte nada.

# Tus tres decisiones

Escribí `DECISIONES.md` con tres tuyas: qué elegiste, qué descartaste y qué prueba lo descartó. Corré cada prueba con las dos opciones. Si da lo mismo, buscá otra. No uses las del registro de arriba.

# Tu demostración

Elegí un caso frenado y uno que sale. Mostralos en ese orden a la persona que siguió las instrucciones y pedile que diga antes qué espera. Después, que elija un caso y proponga una decisión distinta de una de las tuyas. Contestale con una prueba. Si no la tenés, decí «eso no lo probé» y anotá cuál haría falta.

Si estás a solas, escribí qué debería pasar antes de correr cada caso. Después pasale tu `DECISIONES.md` a un asistente de IA y pedile que proponga una decisión distinta de una de las tuyas, o escribí vos la mejor defensa de una opción que descartaste. Contestá igual, con una prueba.

# Con qué se corrige

- Alguien, o vos otro día, llegó de la carpeta limpia a un reclamo atendido usando solo `ENTREGA.md`.
- Cada traba de la tabla tiene un cambio en el texto.
- Las opciones descartadas son razonables: otra persona las podría defender.
- Cada prueba da un resultado con lo que elegiste y otro con lo que descartaste.
- La demostración empieza por el caso frenado, y lo que se esperaba quedó dicho o escrito antes de verlo.
