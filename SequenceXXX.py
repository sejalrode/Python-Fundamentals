def CircleArea(Rad, PI = 3.14  ):
    Area = PI * Rad * Rad
    return Area

def main():
    print("Enetr radius of circle : ")
    radius = float(input())

    result = CircleArea(radius)
    print("Area of circle is : ",result)
    
    result = CircleArea(radius,7.12)
    print("Area of circle is : ",result)
    
if __name__ == "__main__":
    main()

'''
Enetr radius of circle :
4.0
Area of circle is :  50.24
Area of circle is :  113.92
'''