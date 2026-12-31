def factorial(n):
    fact = 1
    for i in range (1 , n + 1):
        fact = fact * i

    return fact
resultat = factorial(0)
print(resultat)


def est_carre_parfait(a):
    if a < 0:
        return False
    for i in range ( a + 1):
        if i * i == a:
            return True

    return False

b = est_carre_parfait(49)
c = est_carre_parfait(50)
print(b)
print(c)


        





