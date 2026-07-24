def main():
    print("Enter your age : ")
    Age = int(input())

    if(Age < 18):
        print("You are not elgible for voting")   
    else:
        print("You are eligible for voting")

if __name__ == "__main__":
    main()

'''
Enter your age :
21
You are eligible for voting
'''