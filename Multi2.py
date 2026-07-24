import os  

def main():
    print("PID of current process is : ",os.getpid())
    print("PID of parent process is : ",os.getppid())

if __name__ == "__main__":
    main()


#Parent process is cmd so it is fixed and child(current) process is python code
'''
PID of current process is :  7084
PID of parent process is :  14844

PID of current process is :  12100
PID of parent process is :  14844
'''