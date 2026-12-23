"""Paso 4. Nada se envía sin una persona. / Step 4. Nothing is sent without a person."""


class SinAprobar(Exception):
    """Alguien intentó enviar un borrador que nadie aprobó. / Someone tried to send an unapproved draft."""


def aprobar(con, borrador, persona):
    """Anotá en borradores quién aprobó ese borrador (la columna aprobado_por). Si persona está
    vacía, lanzá ValueError. borrador es el id. Al terminar, el cambio tiene que quedar confirmado
    en la base.

    EN: Record who approved that draft (the aprobado_por column of borradores). If persona is empty,
    raise ValueError. borrador is the id. The change must be committed to the database when you finish.
    """
    raise NotImplementedError("Paso 4: completá aprobar / Step 4: fill in aprobar")


def editar(con, borrador, texto):
    """Cambiá el texto. La aprobación era para el texto anterior: tiene que caerse.
    Al terminar, el cambio tiene que quedar confirmado en la base.

    EN: Change the text. The approval was for the previous text, so it must be dropped.
    The change must be committed to the database when you finish.
    """
    raise NotImplementedError("Paso 4: completá editar / Step 4: fill in editar")


def enviar(con, borrador):
    """Copiá a enviados el id, el texto y quién lo aprobó. Si nadie lo aprobó, lanzá SinAprobar y no
    escribas nada. Enviar dos veces deja un solo envío. Al terminar, el envío tiene que quedar confirmado
    en la base.

    EN: Copy the id, the text and who approved it to enviados (sent). If nobody approved it, raise
    SinAprobar and write nothing. Sending twice leaves a single message. It must be committed to the database
    when you finish.
    """
    raise NotImplementedError("Paso 4: completá enviar / Step 4: fill in enviar")
