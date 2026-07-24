import sys

def Addition(No1, No2):
    Ans = 0
    Ans = No1 + No2
    return Ans

def main():
    if (len(sys.argv) != 3):
        print("Insufficient number of arguments")
        return 

    value1 = int(sys.argv[1])
    value2 = int(sys.argv[2])

    Result = Addition(value1,value2)

    print("Addition is : ",Result)
    
if __name__ == "__main__":
    main()

'''
>python CommandLine6.py 10 11
Addition is :  21

python CommandLine6.py 10
Insufficient number of arguments
'''

