PI = 3.14   #(this line gets executed first and memory gets allocated for PI)

def main():
    print("Enetr radius of circle : ")
    radius = float(input())

    Area = PI * radius * radius

    print("Area of circle is : ",Area)
    
if __name__ == "__main__":
    main()

'''
Enetr radius of circle :
4.0
Area of circle is :  50.24
'''