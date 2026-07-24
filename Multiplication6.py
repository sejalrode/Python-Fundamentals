import Arithematic

print("Value of __name__ is : "+__name__)  #Special Variable

print("Enter first number : ")
no1 = int(input())

print("Enter second number :")
no2 = int(input())

ans = Arithematic.Multiplication(no1,no2)

print("Multiplication is : ",ans)

print("Value of Marks is : ",Arithematic.Marks)


'''
Value of __name__ is : __main__
Enter first number :
12
Enter second number :
10
Value of __name__ from module is : Arithematic
Multiplication is :  120
Value of Marks is :  99.9
'''