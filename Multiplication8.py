import Arithematic

def main():
    print("Enter first number : ")
    no1 = int(input())

    print("Enter second number : ")
    no2 = int(input())

    ans = Arithematic.Multiplication(no1,no2)

    print("Multiplication is : ",ans)

if __name__ == "__main__":
    main()


'''
Enter first number :
12
Enter second number :
10
Value of __name__ from module is : Arithematic
Multiplication is :  120
'''