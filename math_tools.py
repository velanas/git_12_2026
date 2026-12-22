# 1. Fonction
def f(x):
    return x ** 2


a, b = 0, 3
n = 1000
step = (b - a) / n
x = [a + i * step for i in range(n + 1)]
resultat = step * (sum(f(value) for value in x) - (f(a) + f(b)) / 2)

# Utiliser une règle de Simpson comme référence indépendante.
def simpson(func, low, high, intervals=1000):
    if intervals % 2:
        intervals += 1
    h = (high - low) / intervals
    total = func(low) + func(high)
    total += 4 * sum(func(low + i * h) for i in range(1, intervals, 2))
    total += 2 * sum(func(low + i * h) for i in range(2, intervals, 2))
    return total * h / 3


reference = simpson(f, a, b)
erreur = abs(reference - 9)

# 6. Vérification
print("Trapèzes :", resultat)
print("quad     :", reference)
print("Exact    : 9")