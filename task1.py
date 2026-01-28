def task1(array):
    X = -999
    Y = -999
    for i in array:
        if X >= 0 and Y >= 0:
            if X < Y:
                print(Y-X)
                return Y-X
            if X > Y:
                print(X-Y)
                return X-Y
        elif i == "X":
            X = array.index(i)
        elif i == "Y":
            Y = array.index(i)
    if X >= 0 and Y >= 0:
        if X < Y:
            print(Y-X)
            return Y-X
        if X > Y:
            print(X-Y)
            return X-Y

task1([" ", ' ', 'Y', ' ', "X"])