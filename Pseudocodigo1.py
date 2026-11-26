

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=", ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)

# Crear árbol binario
raiz = Nodo(50)
raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)
raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)
raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)

# Mostrar recorrido
print("Resultado:")
preorden(raiz)
