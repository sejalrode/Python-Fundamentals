def CheckEven(No):
    if (No % 2 == 0):
        return True
    else:
        return False

Ret = CheckEven(10)
if Ret == True:
    print("Even Number")
else:
    print("Odd Number")