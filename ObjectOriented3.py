class Employee:
    CompanyName = "Marvellous"      #Class Variable

    def __init__(self, A, B, C):
        print("Inside constructor")
        self.Name = A       #Instance Variables
        self.Salary = B
        self.City = C

    def __del__(self):
        print("Inside destructor")

def main():
    print("Class Variable : "+Employee.CompanyName)

    emp1 = Employee('Rahul',15000, 'Pune')
    emp2 = Employee('Pooja',25000, 'Mumbai')

    print("Employee Name : "+emp1.Name)
    print("Employee Salary : ",emp1.Salary)
    print("Employee City : "+emp1.City)

if __name__ == "__main__":
    main()