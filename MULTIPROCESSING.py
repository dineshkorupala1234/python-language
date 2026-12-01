# MULTIPROCESSING :Multiprocessing in Python is a technique that our program run multiple tasks at the exact same time by using separate CPU cores
#Use of Multi procssing : >For cpu bond taks 
#                         > true parallelism 

from multiprocessing import Process
def greet(name):
    print(f"Hello{name}")
if __name__ == "__main__":
    Process = Process(target=greet,args=(" dinesh",))
    Process.start()
    Process.join()
    print("process done ") 
       
'''PROCESS AND PROCESS POOLS : We use this to work parallely on the cpu cores, and ther ewill be huge differnce in handling the work  

 PROCESS : Process is an independent instance of running a program , it has its own memory space and system resurces 
 PROCESS POOL : A process pool is a software desgin pattern that mainatain pre initilzed fixed number of worker process in memory     
'''
#PROCESS POOL 

from concurrent.futures import ProcessPoolExecutor
def square(number):
    return number*number
if __name__ == "__main__":
    number=[2,32,234,]
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(square,number))
        print (results)
        