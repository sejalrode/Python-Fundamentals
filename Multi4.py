import threading

def Display():
    print("Inside Display")

def main():
    print("Inside main")
    T1 = threading.Thread(target = Display)#Display is a callback function called by PVM
    T1.start()

if __name__ == "__main__":
    main()


