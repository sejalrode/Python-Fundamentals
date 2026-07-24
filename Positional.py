def CalculatePercentage(Total,Obtained):
    output = ((Obtained / Total) * 100)
    return output

def main():
    print("Enter total marks :")
    value1 = int(input())
    
    print("Enter obtained marks : ")
    value2 = int(input())

    result = CalculatePercentage(value1,value2) # Positional Argument

    print("Percentage is : ",result)

if __name__ == "__main__":
    main()



#int/int = float
#float * int = float

'''
Enter total marks :
500
Enter obtained marks :
450
Percentage is :  90.0
'''