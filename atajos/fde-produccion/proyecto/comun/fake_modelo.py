"""Un fake model: no hay ningún modelo. Busca respuestas ya escritas, con sus errores incluidos.

Las escribió quien armó este proyecto, en casos/respuestas.json. Por eso no sirven para saber qué
tan bueno es un modelo real. Los tokens también son inventados.

EN: A fake model: there is no model here. It looks up answers written in advance, mistakes included.
Whoever built this project wrote them, in casos/respuestas.json. So they tell you nothing about how
good a real model is. The token counts are made up too.
"""

from comun.datos import leer_json


class FakeModel:
    def __init__(self, version="v1", caido=False):
        self.version = version
        self.caido = caido
        self._respuestas = leer_json("casos/respuestas.json")[version]

    def responder(self, prompt, clave, timeout=None):
        """Devuelve {"texto", "tokens_entrada", "tokens_salida"}. La clave es el número de mensaje: un
        modelo real no la necesita, usaría el prompt.
        Lanza ConnectionError si está caído y TimeoutError si tardaría más que timeout segundos.
        No espera de verdad: la demora también está escrita.
        EN: Returns {"texto", "tokens_entrada", "tokens_salida"}. The key is the message number: a real
        model doesn't need it, it would use the prompt. Raises ConnectionError when it is down and
        TimeoutError when it would take longer than timeout seconds. It doesn't really wait."""
        if self.caido:
            raise ConnectionError("fake model caído / fake model down")
        r = self._respuestas[clave]
        if timeout is not None and r.get("demora", 1) > timeout:
            raise TimeoutError(f"más de {timeout} s / over {timeout} s")
        return {c: r[c] for c in ("texto", "tokens_entrada", "tokens_salida")}
