def task2(array):
    Z = 0
    n = len(array)
    for i in array:
        if n%i == 0:
            Z += (i^2)
    return Z