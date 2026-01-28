import math
def task3(n):
    simples = {'2': 0, '3': 0, '5': 0, '7': 0, '11': 0, '13': 0}
    fact = math.factorial(n)
    # print('awfafawf')
    # print(fact)
    dec = fact
    for i in simples:
        while dec%int(i) == 0:
            dec = dec/int(i)
            simples[i] +=1
    z = 1
    z1 = ""
    for i in simples:
        if simples[i] > 0:
            z *= int(i)**simples[i]
    for i in simples:
        if simples[i] == 1:
            z1 += i + ' * '
        elif simples[i] > 0:
            z1 += i +'^'+str(simples[i]) + ' * '
    z1 = z1[:-3]
        

    print(z1)
    # print(simples)
    # print(z)
# print()
task3(12)