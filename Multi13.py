import os
import time

def fun(no):
    print("PID is : ",os.getpid())
    sum = 0
    for i in range(no):
        sum = sum + (i*i*i)
    return sum

def main():
    start_time = time.time()

    data = [1000000,2000000,3000000,4000000,5000000,6000000,7000000,8000000,9000000,10000000]
    result = []

    for i in data:
        result.append(fun(i))
    
    print(result)

    end_time = time.time()

    print("Execution time is : ",end_time - start_time)

if __name__ == "__main__":
    main()


'''
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
PID is :  14412
[249999500000250000000000, 3999996000001000000000000, 20249986500002250000000000, 63999968000004000000000000, 156249937500006250000000000, 323999892000009000000000000, 600249828500012250000000000, 1023999744000016000000000000, 1640249635500020250000000000, 2499999500000025000000000000]
Execution time is :  7.4478089809417725
'''