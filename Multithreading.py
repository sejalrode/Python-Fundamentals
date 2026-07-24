import threading

def fun():
    print("Hello from : ",threading.current_thread().name)

t1 = threading.Thread(target = fun)
t2 = threading.Thread(target = fun)

t1.start()
t2.start()

t1.join()
t2.join()