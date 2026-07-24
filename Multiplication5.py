#import Arithematic
#from Arithematic import Multiplication 
import Arithematic as A     #(import with alias)

print("Enter first number : ")
no1 = int(input())

print("Enter second number :")
no2 = int(input())

ans = A.Multiplication(no1,no2)

print("Multiplication is : ",ans)

print("Value of Marks is : ",A.Marks)


'''
Enter first number :
12
Enter second number :
10
Value of __name__ from module is : Arithematic
Multiplication is :  120
Value of Marks is :  99.9
'''