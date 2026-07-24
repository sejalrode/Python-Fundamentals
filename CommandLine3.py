import sys

def main():
    print("Number of command line arguments are : ",len(sys.argv))
    
    print("List of command line arguments are : ")
    for value in sys.argv:
      print(value)

if __name__ == "__main__":
    main()

'''
Number of command line arguments are :  4
List of command line arguments are :
CommandLine3.py
AI
Pune
21
'''

