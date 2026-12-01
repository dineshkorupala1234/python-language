# Concurrency means , when a program manages multiple tasks , during overlaping of time the tasks may turns while waiting or run at the same time usign multiple threads or processes

# SYNCHRONOUS 
''' Here the opearations run one after another , each opeartions waits for the previous one to finish 
'''
import time
def task(name , seconds):
    print(f"starting{name}")
    time.sleep(seconds)
    print(f"Finished{name}")
task(" A",1)
task(" A",2)

# ASYCHRONOUS 
# Here while one operation is waiting , another can make progress and this is useful for many I/O tasks such as network requests 
import asyncio
async def task(name,seconds):
    print(f"strating{name}")
    await asyncio.sleep(seconds)
    print(f"finished{name}")
async def main():  
    await asyncio.gather(task(" A",1),task(" B",1))
asyncio.run(main())

#THREADS :Multiple threads can run within one process and share its memory , threads are useful for overpaling blocking I/O, such as waiting for files or network requests 
# PROCESSES : Each processes has its own memory , multiple process can run cpu heavy work in parallel across processor cores 
    
