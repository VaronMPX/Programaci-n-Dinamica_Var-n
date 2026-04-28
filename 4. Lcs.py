v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"
m, n = len(v1), len(v2)

dp = [[0] * (n + 1) for _ in range(m + 1)]

for i in range(1, m + 1):
    for j in range(1, n + 1):
        if v1[i-1] == v2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

print("--- Tabla DP ---")
header = f"  {'':>4}  ε  " + "  ".join(c for c in v2)
print(header)
print("  " + "-" * (n * 3 + 10))
print(f"  ε   " + "  ".join(str(dp[0][j]) for j in range(n + 1)))
for i in range(1, m + 1):
    fila = f"  {v1[i-1]}   " + "  ".join(str(dp[i][j]) for j in range(n + 1))
    print(fila)

print(f"\n  Longitud LCS: {dp[m][n]}")

print("\n--- Backtracking ---")
i, j = m, n
lcs = []
while i > 0 and j > 0:
    if v1[i-1] == v2[j-1]:
        lcs.append(v1[i-1])
        i -= 1
        j -= 1
    elif dp[i-1][j] >= dp[i][j-1]:
        i -= 1
    else:
        j -= 1

lcs.reverse()
lcs_str = "".join(lcs)

print(f"\n  v1:  {v1}")
print(f"  v2:  {v2}")
print(f"  LCS: {lcs_str}  (longitud {len(lcs_str)})")
print(f"  Similitud: {len(lcs_str) / max(m, n) * 100:.1f}%")
print(f"\n  La LCS representa los fragmentos que NO cambiaron entre versiones.")
