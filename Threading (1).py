import threading
import time 

def print_1():
    time.sleep(2)
    print(threading.current_thread().name,"is starting")


def print_2():
        print("Thread 2 is starting")


a=threading.Thread(target=print_1,name="hamada")
b=threading.Thread(target=print_2)

a.start()
b.start()