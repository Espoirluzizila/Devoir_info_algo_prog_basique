# Méthode de Cramer - Exemple fixe

# Coefficients du système
a1, b1, c1, d1 = 2, 3, -1, 5
a2, b2, c2, d2 = 4, -1, 5, 6
a3, b3, c3, d3 = -2, 7, 2, 14

# Déterminant principal
Delta = (a1 * (b2 * c3 - b3 * c2)
        - b1 * (a2 * c3 - a3 * c2)
        + c1 * (a2 * b3 - a3 * b2))

if Delta == 0:
    print("Pas de solution unique")
    exit()

# Déterminant DeltaX
DeltaX = (d1 * (b2 * c3 - b3 * c2)
         - b1 * (d2 * c3 - d3 * c2)
         + c1 * (d2 * b3 - d3 * b2))

# Déterminant DeltaY
DeltaY = (a1 * (d2 * c3 - d3 * c2)
         - d1 * (a2 * c3 - a3 * c2)
         + c1 * (a2 * d3 - a3 * d2))

# Déterminant DeltaZ
DeltaZ = (a1 * (b2 * d3 - b3 * d2)
         - b1 * (a2 * d3 - a3 * d2)
         + d1 * (a2 * b3 - a3 * b2))

# Solutions
x = DeltaX / Delta
y = DeltaY / Delta
z = DeltaZ / Delta

print("x =", x)
print("y =", y)
print("z =", z)

