PI = 3.14  

def CircleArea(Rad):
    Area = PI * Rad * Rad
    return Area

def main():
    print("Enetr radius of circle : ")
    radius = float(input())
    
    result = CircleArea(Rad = radius)

    print("Area of circle is : ",result)
    
if __name__ == "__main__":
    main()

'''
Enetr radius of circle :
4.0
Area of circle is :  50.24
'''