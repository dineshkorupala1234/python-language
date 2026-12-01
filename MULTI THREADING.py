''' > Multi threading means running several threads in within one program 
    > The thread is a path of work that program carries out
    > Threads in same program use same variables and data  
'''
 # THREAD : A thread is a smallest unit of execution inside a process 
''' SYNCHRONIZATION :  when multiple threads modifing a data , we use the synchronization to controll the bugs 
    LOCK : To maintain that control we use this lock , it is just a safety mechanisam to control 
'''
# GIL :  GLOBAL INTERPRETER LOCK 
# Oka time lo only oka thread matrame python code in execute cheyadaniki allow chesey oka master lock 


# CREATING THREADS WITH THREADING 
import threading
import time 
def task (name):
    print(f"{name} started")
    time.sleep(1)
    print(f"{name}finished")
thread1 = threading.Thread(target=task, args=("Task 1",))
thread2 = threading.Thread(target=task, args=("Task 2",))
thread1.start()
thread2.start()
thread1.join()
thread2.join()
print("all tasks are finished")