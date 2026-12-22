Un taller ficticio emite vales con un simulador. Cada solicitud nueva válida crea un vale. Mientras una clave siga guardada, repetirla con los mismos datos devuelve el vale anterior y cambiar los datos genera un rechazo. Todos los envíos terminan antes del siguiente.

| Turno | Pedido | Clave | Valor | Registro |
|---|---|---|---:|---|
| 1 | X | J1 | 15 | Se emite V1 y se pierde la respuesta |
| 2 | X | J1 | 15 | Llega al simulador |
| 3 | Y | J2 | 15 | Llega al simulador |
| 4 | Y | J2 | 18 | Llega al simulador |

Las claves siguen guardadas hasta el final del turno 4. Al día siguiente se confirma que J1 fue eliminada. El pedido X sigue marcado como pendiente en el taller.

Reconstruí los vales y su valor total. Decidí qué hacer con X y calculá el efecto de reenviarlo sin investigar.
