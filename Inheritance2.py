class Circle:
    PI = 3.14

    def __init__(self, A):
        print("Inside Circle constructor")
        self.Radius = A
    
    def CalculateArea(self):
        Ans = 0.0
        Ans = Circle.PI * self.Radius * self.Radius
        return Ans

class CircleX(Circle):
    def __init__(self,A):
        print("Inside CircleX constructor")
        super().__init__(A)

    def CalculateCircumference(self):
        Ans = 0.0
        Ans = 2 * Circle.PI * self.Radius
        return Ans

def main():
    obj = CircleX(10.5)

    ret = obj.CalculateArea()
    print("Area of circle is : ",ret)

    ret = obj.CalculateCircumference()
    print("Circumference of circle is : ",ret)

if __name__ == "__main__":
    main()

#In Python constructor of the object we created is only called.
#(i.e. construcor of parent class is not called automatically like c++ or java[constructor calling sequence])
#so we have to call parent class constructor explicitly using super() in child class