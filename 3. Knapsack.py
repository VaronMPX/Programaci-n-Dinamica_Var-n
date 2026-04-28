proyectos = [
    {"nombre": "HealthTech", "roi": 7, "costo": 3},
    {"nombre": "AI Startup",  "roi": 9, "costo": 5},
    {"nombre": "GreenTech",   "roi": 4, "costo": 2},
    {"nombre": "Fintech",     "roi": 6, "costo": 4},
]
W = 10
n = len(proyectos)

dp = [[0] * (W + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    costo = proyectos[i-1]["costo"]
    roi   = proyectos[i-1]["roi"]
    for w in range(W + 1):
        if costo <= w:
            dp[i][w] = max(dp[i-1][w], roi + dp[i-1][w - costo])
        else:
            dp[i][w] = dp[i-1][w]

print("--- Tabla DP ---")
header = f"  {'Proyecto':<14}" + "".join(f" w={w}" for w in range(W + 1))
print(header)
print("  " + "-" * 60)
print(f"  {'[base]':<14}" + "".join(f"   {0:>2}" for _ in range(W + 1)))
for i in range(1, n + 1):
    fila = f"  {proyectos[i-1]['nombre']:<14}"
    for w in range(W + 1):
        fila += f"   {dp[i][w]:>2}"
    print(fila)

print(f"\n  ROI máximo: ${dp[n][W]}M")

print("\n--- Backtracking ---")
w = W
seleccionados = []
for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        seleccionados.append(proyectos[i-1])
        print(f"  ✓ Incluir: {proyectos[i-1]['nombre']}")
        w -= proyectos[i-1]["costo"]
    else:
        print(f"  ✗ Omitir:  {proyectos[i-1]['nombre']}")

print(f"\n  Cartera óptima: {[p['nombre'] for p in seleccionados]}")
print(f"  Costo total:    ${sum(p['costo'] for p in seleccionados)}M")
print(f"  ROI total:      ${sum(p['roi'] for p in seleccionados)}M")
