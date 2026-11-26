
from collections import deque

# Crear clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

# Recorrido Inorden
def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=", ")
        inorden(nodo.derecho)

# Recorrido Postorden
def postorden(nodo):
    if nodo is not None:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=", ")

# Recorrido por niveles
def por_niveles(raiz):
    if raiz is None:
        return

    cola = deque()
    cola.append(raiz)

    while cola:
        nodo = cola.popleft()
        print(nodo.valor, end=", ")

        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)

        if nodo.derecho is not None:
            cola.append(nodo.derecho)

# Crear árbol binario
raiz = Nodo(50)
raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)
raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)
raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)

# Mostrar resultados
print("Recorrido Inorden:")
inorden(raiz)

print("\n\nRecorrido Postorden:")
postorden(raiz)

print("\n\nRecorrido por niveles:")
por_niveles(raiz)
