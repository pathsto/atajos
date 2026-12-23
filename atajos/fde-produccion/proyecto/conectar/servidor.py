"""Un servidor MCP mínimo, para ver qué viaja. / A minimal MCP server, to see what travels.

Lo lanza cliente.py: no hace falta correrlo a mano. Lee un mensaje JSON-RPC por línea en la entrada
y contesta uno por línea en la salida, como pide el transporte stdio de MCP, versión 2026-07-28.
Sirve para aprender. En un trabajo real se usa el SDK oficial.

EN: cliente.py launches it: no need to run it by hand. It reads one JSON-RPC message per line on
stdin and answers one per line on stdout, as MCP's stdio transport asks, version 2026-07-28.
It's for learning. Real work uses the official SDK.
"""

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from comun.esquema import abrir  # noqa: E402
from comun.importar import importar  # noqa: E402
from comun.textos import t  # noqa: E402
from elegir import VARIABLE, paso  # noqa: E402

if "--solucion" in sys.argv:
    from consulta_solucion import buscar
else:
    from consulta import buscar

VERSION = "2026-07-28"
META = "io.modelcontextprotocol/"
QUIEN_SOY = {META + "serverInfo": {"name": "soderia", "version": "1.0.0"}}

HERRAMIENTA = {
    "name": "estado_pedido",
    "description": t("Dice qué se sabe de la entrega de un pedido del cliente que se está atendiendo. Solo lee.",
                     "Says what is known about the delivery of an order from the customer being served. Read-only."),
    "inputSchema": {
        "type": "object",
        "properties": {"pedido": {"type": "string", "pattern": "^P-[0-9]{3}$",
                                  "description": t("Número de pedido, por ejemplo P-320", "Order number, for example P-320")}},
        "required": ["pedido"],
        "additionalProperties": False,
    },
}


class ErrorDeProtocolo(Exception):
    def __init__(self, codigo, mensaje, datos=None):
        super().__init__(mensaje)
        self.error = {"code": codigo, "message": mensaje, **({"data": datos} if datos else {})}


def base_de_solo_lectura():
    """La semana de la sodería en memoria. Después de cargarla, SQLite rechaza cualquier escritura.
    EN: The week's data in memory. Once loaded, SQLite rejects any write."""
    os.environ[VARIABLE] = "solucion"
    con = abrir()
    importar(con, paso(1), paso(2), paso(3))
    con.execute("PRAGMA query_only = ON")
    return con


def llamar(con, cliente, params):
    if params.get("name") != HERRAMIENTA["name"]:
        raise ErrorDeProtocolo(-32602, f"Unknown tool: {params.get('name')}")
    argumentos = params.get("arguments")
    pedido = argumentos.get("pedido") if isinstance(argumentos, dict) else None
    # El esquema le avisa al cliente qué mandar. Quien lo hace cumplir es esta línea.
    # EN: The schema tells the client what to send. This line is what enforces it.
    if not isinstance(pedido, str) or not re.fullmatch(r"P-[0-9]{3}", pedido) or set(argumentos) != {"pedido"}:
        return {"content": [{"type": "text", "text": t("Mandá un solo pedido, con la forma P-320.",
                                                       "Send a single order, in the form P-320.")}], "isError": True}
    datos = buscar(con, pedido, cliente)
    if datos is None:
        return {"content": [{"type": "text", "text": t("No hay un pedido con ese número para este cliente.",
                                                       "There is no order with that number for this customer.")}], "isError": True}
    return {"content": [{"type": "text", "text": json.dumps(datos, ensure_ascii=False)}],
            "structuredContent": datos, "isError": False}


def contestar(con, cliente, pedido):
    metodo, params = pedido.get("method"), pedido.get("params", {})
    meta = params.get("_meta", {}) if isinstance(params, dict) else None
    if not isinstance(meta, dict):
        raise ErrorDeProtocolo(-32602, "Invalid params")
    if metodo == "initialize":  # Lo mandan los clientes de versiones anteriores. / Sent by clients on earlier versions.
        raise ErrorDeProtocolo(-32601, "Method not found: initialize", {"supported": [VERSION]})
    if META + "protocolVersion" not in meta or META + "clientCapabilities" not in meta:
        raise ErrorDeProtocolo(-32602, "Missing required _meta fields")
    if meta[META + "protocolVersion"] != VERSION:
        raise ErrorDeProtocolo(-32022, "Unsupported protocol version",
                               {"supported": [VERSION], "requested": meta[META + "protocolVersion"]})
    if metodo == "server/discover":
        r = {"supportedVersions": [VERSION], "capabilities": {"tools": {}}, "ttlMs": 0, "cacheScope": "private"}
    elif metodo == "tools/list":
        r = {"tools": [HERRAMIENTA], "ttlMs": 0, "cacheScope": "private"}
    elif metodo == "tools/call":
        r = llamar(con, cliente, params)
    else:
        raise ErrorDeProtocolo(-32601, f"Method not found: {metodo}")
    return {"resultType": "complete", **r, "_meta": QUIEN_SOY}


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    con, cliente = base_de_solo_lectura(), os.environ.get("CLIENTE_EN_ATENCION", "")
    for linea in sys.stdin:  # Termina cuando el cliente cierra la entrada. / Ends when the client closes stdin.
        respuesta = {"jsonrpc": "2.0"}
        try:
            pedido = json.loads(linea)
        except ValueError:
            respuesta["error"] = {"code": -32700, "message": "Parse error"}
        else:
            if not isinstance(pedido, dict) or "method" not in pedido:
                respuesta["error"] = {"code": -32600, "message": "Invalid Request"}
            elif "id" not in pedido:
                continue  # Una notificación no se contesta. / A notification gets no answer.
            else:
                respuesta["id"] = pedido["id"]
                try:
                    respuesta["result"] = contestar(con, cliente, pedido)
                except ErrorDeProtocolo as e:
                    respuesta["error"] = e.error
        print(json.dumps(respuesta, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
