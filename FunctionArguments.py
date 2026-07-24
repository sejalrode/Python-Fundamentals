print("Demonstartion of Types of Function Arguments")

#Position Arguments
def Batches1(name,fees):
    print("Batch name is : ",name)
    print("Fees are : ",fees)
print("Demonstartion of Position Arguments")
Batches1('Python',5000)
Batches1(5000,'Angular')

#Keyword Arguments
def Batches2(name,fees):
    print("Batch name is : ",name)
    print("Fees are : ",fees)
print("Demonstartion of Keyword Arguments")
Batches2(fees = 9000, name = 'PPA')
Batches2(name = 'LB', fees = 7500)

#Default Arguments
def Batches3(name,fees = 5000):
    print("Batch name is : ",name)
    print("Fees are : ",fees)
print("Demonstartion of Default Arguments")
Batches3('Angular',7500)
Batches3('Angular')
Batches3(fees = 9000, name = 'PPA')
Batches3(name = 'LB')

#Variable no of arguments
def Add(*no):
    ans = 0
    for i in no:
        ans = ans + i
    return ans
print("Demonstration of variable no of arguments")
ret = Add(10,20,30)
print("Addition is : ",ret)

ret = Add(10,20,30,40,50,60)
print("Addition is : ",ret)

ret = Add(10,20)
print("Addition is : ",ret)

#Keyword variable no of arguments
def StudentInfo(**other):
    print(other)
    for i,j in other.items():
        print(i,j)
print("Demonstration of keyword variable no of arguments")
StudentInfo(age = 28, address = "Karve Road", mobile = 9156774849, company = "Marvellous")


'''
Demonstartion of Types of Function Arguments
Demonstartion of Position Arguments
Batch name is :  Python
Fees are :  5000
Batch name is :  5000
Fees are :  Angular
Demonstartion of Keyword Arguments
Batch name is :  PPA
Fees are :  9000
Batch name is :  LB
Fees are :  7500
Demonstartion of Default Arguments
Batch name is :  Angular
Fees are :  7500
Batch name is :  Angular
Fees are :  5000
Batch name is :  PPA
Fees are :  9000
Batch name is :  LB
Fees are :  5000
Demonstration of variable no of arguments
Addition is :  60
Addition is :  210
Addition is :  30
Demonstration of keyword variable no of arguments
{'age': 28, 'address': 'Karve Road', 'mobile': 9156774849, 'company': 'Marvellous'}
age 28
address Karve Road
mobile 9156774849
company Marvellous
'''


