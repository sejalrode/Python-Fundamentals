def Increase(A):
    return A+1

def Demo(Task, Value):
    Result = []

    for no in Value:
        Ret = Task(no)
        Result.append(Ret)

    return Result

Data = [13,17,10,14,11]

RData = list(Demo(Increase,Data))
print(RData)
