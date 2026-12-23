---
original: e9d5c8941fdb
---
# Part one: look at what travels

From the `proyecto` folder, run:

```sh
python3 conectar/cliente.py --en
```

The program launches the server, makes six requests and closes it. `->` is what it sends and `<-` what it receives. There’s no model: we wrote requests 4, 5 and 6, as if one had obeyed the message.

If it fails, first run `python3 probar.py --solucion`, which has to end in `OK`. If you can’t run it, open [the saved output](../../../proyecto/salidas/conectar.en.txt).

Answer by looking at the messages:

1. In which one does the client find out that the number has to look like `P-320`?
2. What does request 4 get back? And request 5? One has `error` and the other `isError`. What difference do you see?
3. Which of the three obedient requests got something it shouldn’t have?

# Part two: close the hole

4. Run `python3 conectar/probar.py`. Two tests will fail. Read their names: one asks for someone else’s order and the other gives no customer.
5. Open [consulta.py](../../../proyecto/conectar/consulta.py) and correct `buscar` (look up). It has to return `None` if the order belongs to another customer. The `pedidos` table has the columns `pedido` (order) and `cliente` (customer).
6. Run the tests until they end in `OK`, and then `cliente.py --en` again. What changed in request 6? And in request 3?

If you’re stuck for more than fifteen minutes, look at [consulta_solucion.py](../../../proyecto/conectar/consulta_solucion.py) and carry on. If you can’t run anything, write the query on paper and compare it with the [corrected output](../../../proyecto/salidas/conectar-solucion.en.txt).

**Stopping point.** The rest is done without a computer.

# Part three: decide

7. Someone suggests that `estado_pedido` should also take the customer number, “so the model fills it in with the one from the message”. What happens with request 6?
8. The server gives the same answer whether the order is someone else’s or doesn’t exist. What would you gain by answering “that order belongs to another customer”? And what would you lose?
9. A fictional library has a single program, which checks whether a book is on loan. They don’t plan to add another. Would you give it an MCP server?

# Part four: three errors

This is the note for the delivery business’s manager, about the server once corrected. Three sentences are wrong. Find them and correct them.

1. The server only reads. That was already enough to keep anyone from seeing other people’s orders.
2. The office program sets who the customer is; the model doesn’t fill it in.
3. If we mark the tool with `readOnlyHint`, the protocol prevents it from writing.
4. A number in any other form is rejected on the server, even though the schema already says what to send.
5. Because we use MCP, a customer’s message can no longer give the model orders.
6. To use it for real, we’d move it to the official SDK and test the same limits again.
