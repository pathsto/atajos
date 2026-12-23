"""Las tablas, en SQLite. / The tables, in SQLite."""

import sqlite3

TABLAS = """
CREATE TABLE IF NOT EXISTS pedidos (
    pedido TEXT PRIMARY KEY, cliente TEXT NOT NULL, nombre TEXT, telefono TEXT,
    fecha TEXT NOT NULL, zona TEXT, bidones INTEGER
);
-- Un renglón por aviso distinto. / One row per distinct notice.
CREATE TABLE IF NOT EXISTS eventos (
    evento TEXT PRIMARY KEY, pedido TEXT, cliente TEXT NOT NULL,
    momento TEXT NOT NULL, estado TEXT NOT NULL
);
-- La oficina le paga al repartidor cada visita en la que no había nadie.
-- No tiene clave única a propósito: si procesás dos veces, se paga dos veces.
-- EN: The office pays the driver for each visit where nobody was home.
-- There is no unique key on purpose: process it twice and it gets paid twice.
CREATE TABLE IF NOT EXISTS visitas_a_pagar (
    pedido TEXT, momento TEXT NOT NULL
);
-- El resultado de unir. Se rehace entero en cada corrida. / The join's result, rebuilt on every run.
CREATE TABLE IF NOT EXISTS situacion (
    pedido TEXT PRIMARY KEY, estado TEXT NOT NULL, respaldo TEXT NOT NULL,
    momento TEXT, evento TEXT
);
CREATE TABLE IF NOT EXISTS borradores (
    id INTEGER PRIMARY KEY, mensaje TEXT NOT NULL, pedido TEXT, texto TEXT NOT NULL,
    aprobado_por TEXT
);
-- Lo que «se envió». Nada sale de esta tabla. / What was "sent". Nothing leaves this table.
CREATE TABLE IF NOT EXISTS enviados (
    borrador INTEGER PRIMARY KEY, texto TEXT NOT NULL, aprobado_por TEXT NOT NULL
);
"""


def abrir(ruta=":memory:"):
    con = sqlite3.connect(ruta)
    con.row_factory = sqlite3.Row
    con.executescript(TABLAS)
    return con


def filas(con, tabla):
    """Todo el contenido de una tabla, ordenado, para comparar. / A table's contents, sorted, to compare."""
    return sorted((tuple(f) for f in con.execute(f"SELECT * FROM {tabla}")), key=repr)
