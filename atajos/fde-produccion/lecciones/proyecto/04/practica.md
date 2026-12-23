# Primera parte: tu código

1. Completá `aprobar`, `editar` y `enviar` en `base/paso4_aprobar.py`.
2. Corré `python3 probar.py 4` y después `python3 ver.py 4`. Si falla solo `test_lo_guardado_sigue_al_volver_a_abrir`, falta confirmar el cambio en la base: el envío desaparecería al cerrar el programa.

**Corte.** Con las seis pruebas en verde, podés seguir otro día.

# Segunda parte: hacer de oficina

3. El asistente completo necesita también el paso 6, que todavía no escribiste. Por ahora correlo con la solución:

```sh
python3 oficina.py --persona "Tu nombre" --solucion
```

4. Atendé los cuatro primeros reclamos. En cada uno, compará el borrador con el estado antes de aprobar. Dos de los cuatro están incompletos: escribí vos el texto que falta.
5. Salí con `q` y volvé a correrlo. Los que ya enviaste no tienen que aparecer.

Si querés empezar de cero, corré `python3 oficina.py --reiniciar`.

# Tercera parte: rompelo a propósito

Sacá de `editar` lo que hace caer la aprobación y corré `ver.py 4`. ¿Qué texto recibió el cliente y quién figura aprobándolo? Volvé a dejarlo bien.

# Cuarta parte: decidir

**A.** El reclamo M-18 tiene respaldo «inferido». Alguien reemplaza el borrador por: «Tu pedido fue entregado a las 11:20». ¿Lo aprobarías? Escribí tu versión.

**B.** Son las 16:30. Olga aprueba «Todavía no tenemos aviso del repartidor sobre tu pedido», pero el envío queda en cola. A las 16:40 entra el aviso de entrega. A las 16:45 sale el mensaje. Nadie cambió el texto. ¿Qué falló? Proponé un control.
