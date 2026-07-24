def CalculatePercentage(Obtained = 450, Total = 500):
    output = ((Obtained / Total) * 100)
    return output

def main():
    result = CalculatePercentage(350,450)
    print("Percentage is : ",result)

    result = CalculatePercentage(350)
    print("Percentage is : ",result)

    result = CalculatePercentage()
    print("Percentage is : ",result)

if __name__ == "__main__":
    main()

'''
Percentage is :  77.77777777777779
Percentage is :  70.0
Percentage is :  90.0
'''

