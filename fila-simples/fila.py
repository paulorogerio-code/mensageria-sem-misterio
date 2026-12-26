from collections import deque

fila = deque()
fila.append("pedido-1")
fila.append("pedido-2")
while fila:
    print("processando", fila.popleft())
