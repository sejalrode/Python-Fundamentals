class Employee:
    CompanyName = "Marvellous"   #Class Variable   

    def __init__(self, A, B, C):    #Constructor
        print("Inside constructor")
        self.Name = A       #Instance Variable 
        self.Salary = B     #Instance Variable
        self.City = C       #Instance Variable

    def __del__(self):  #Destructor
        print("Inside destructor")

    def DisplayInfo(self):     #Instance Method (self ahe mhanun)
        print("Inside Instance method DisplayInfo")
        print("Employee Name : "+self.Name)
        print("Employee Salary : ",self.Salary)
        print("Employee City : "+self.City)

    @classmethod
    def DisplayCompanyDetails(cls):     #Class Method (cls : class)
        print("Inside Class method DisplayCompanyDetails")
        print("Company Name : "+cls.CompanyName)

    @staticmethod
    def DisplayCompanyPolicy():     #Static Method
        print("Inside Static method DiaplayCompanyPolicy")
        print("All employees are 18+")
        print("Working hours are 9 to 6")
        print("Holidays : Saturday & Sunday")

def main():
    print("Class Variable : "+Employee.CompanyName)
    Employee.DisplayCompanyDetails()

    emp1 = Employee('Rahul',15000, 'Pune')      #Object creation
    emp2 = Employee('Pooja',25000, 'Mumbai')    #Object creation

    print("Employee Name : "+emp1.Name)
    print("Employee Salary : ",emp1.Salary)
    print("Employee City : "+emp1.City)

    emp2.DisplayInfo()  #DisplayInfo(0X200)

    Employee.DisplayCompanyPolicy()

    del emp1
    del emp2

if __name__ == "__main__":
    main()