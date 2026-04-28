denominaciones = [50000, 20000, 10000, 5000, 1000]
monto = 87000

print(f"Monto a dispensar: ${monto:,}")
print("-" * 35)

restante = monto
total_billetes = 0

for billete in denominaciones:
    cantidad = restante // billete
    if cantidad > 0:
        restante -= billete * cantidad
        total_billetes += cantidad
        print(f"  ${billete:,} x {cantidad} = ${billete * cantidad:,}  (restante: ${restante:,})")

print("-" * 35)
print(f"Total billetes usados: {total_billetes}")
print(f"Dispensado: {'OK' if restante == 0 else 'Faltan $' + str(restante)}")


print("\n--- ¿Qué pasa con billete de $7.000? ---")
denominaciones_7k = [50000, 20000, 10000, 7000, 5000, 1000]
restante2 = monto
total2 = 0

for billete in denominaciones_7k:
    cantidad = restante2 // billete
    if cantidad > 0:
        restante2 -= billete * cantidad
        total2 += cantidad
        print(f"  ${billete:,} x {cantidad}")

print(f"Total billetes: {total2}")
print("El $7.000 no es canónico, Greedy puede no ser óptimo en ciertos montos.")
