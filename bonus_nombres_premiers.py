def est_premier(nombre):
    if nombre < 2:
        return False
    for i in range(2 , nombre):
        if nombre % i == 0:
            return False

    return True

a = est_premier(97)
b = est_premier(91)
print(a)
print(b)


def compter_premiers(limite):
    count = 0
    for nombre in range(2, limite + 1):
        if est_premier(nombre):
            count += 1

        
    return count
c = compter_premiers(100)
print(c)



    