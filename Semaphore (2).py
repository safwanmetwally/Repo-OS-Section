import threading
import time 

receptionect = threading.Semaphore(2)

def enter_examinationroom(n):
    print(f"patient {n+1} is waiting for his turn")
    receptionect.acquire()
    print(f"patient {n+1} is in the examinationroom")
    time.sleep(2)
    print(f"patient {n+1} is out of  the examinationroom")
    receptionect.release()

#patients = []
for i in range(3):
    Patient = threading.Thread(target=enter_examinationroom,args=(i,))
    #patients.append(Patient)
    Patient.start()