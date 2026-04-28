import heapq

frecuencias = {"ERROR": 45, "INFO": 120, "WARN": 30, "DEBUG": 80, "TRACE": 15}

class Nodo:
    def __init__(self, simbolo, freq):
        self.simbolo = simbolo
        self.freq = freq
        self.izq = None
        self.der = None
    def __lt__(self, otro):
        return self.freq < otro.freq

def construir_arbol(frecuencias):
    heap = [Nodo(s, f) for s, f in frecuencias.items()]
    heapq.heapify(heap)
    paso = 1
    while len(heap) > 1:
        izq = heapq.heappop(heap)
        der = heapq.heappop(heap)
        padre = Nodo(None, izq.freq + der.freq)
        padre.izq = izq
        padre.der = der
        print(f"  Paso {paso}: '{izq.simbolo}'({izq.freq}) + '{der.simbolo}'({der.freq}) -> nodo({padre.freq})")
        heapq.heappush(heap, padre)
        paso += 1
    return heapq.heappop(heap)

def generar_codigos(nodo, codigo="", codigos={}):
    if nodo is None:
        return
    if nodo.simbolo is not None:
        codigos[nodo.simbolo] = codigo or "0"
        return
    generar_codigos(nodo.izq, codigo + "0", codigos)
    generar_codigos(nodo.der, codigo + "1", codigos)
    return codigos


print("--- Construcción del árbol ---")
raiz = construir_arbol(frecuencias)

codigos = {}
generar_codigos(raiz, "", codigos)

print("\n--- Códigos Huffman ---")
print(f"  {'Palabra':<10} {'Freq':>6}  {'Código':<20} {'Bits/pal':>8}  {'Bits total':>10}")
print("  " + "-" * 58)

total_sin = 0
total_con = 0
import math
bits_fijos = math.ceil(math.log2(len(frecuencias)))

for simbolo, freq in sorted(frecuencias.items(), key=lambda x: -x[1]):
    codigo = codigos[simbolo]
    total_sin += freq * bits_fijos
    total_con += freq * len(codigo)
    print(f"  {simbolo:<10} {freq:>6}  {codigo:<20} {len(codigo):>8}  {freq * len(codigo):>10}")

print(f"\n  Bits sin compresión: {total_sin}")
print(f"  Bits con Huffman:    {total_con}")
print(f"  Ahorro:              {((total_sin - total_con) / total_sin * 100):.1f}%")
