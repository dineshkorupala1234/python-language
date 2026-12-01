# Asychronous programming means by using a single thread it manages multiple tasks at once ,
# by this other works like I/O Operations like API calls , data base quires works does not wait , and at that time it works on another tasks
# it depends on pythons asyncio library and async/await keywords 

#ASYNC 
''' It is used to define asychronous function , such function can pause while waiting for a task to complete, 
allowing other task to run without blocking the program 
'''

import asyncio
async def greet():
    print("Hello !")
    await asyncio.sleep(2)
    print("welcome to hyderbad")
asyncio.run(greet())

#AWAIT
''' It is a suspension point '''
async def example():
    print("Before")
    await asyncio.sleep(0)
print("After")

#ASYNCIO
# It is a python standard library for writting asychronous programs, it provides tools like event loop, tasks, and asynic timers
import asyncio
async def main():
    await asyncio.sleep(1)
    print("Finished writting ")
asyncio.run(main())    

#COROUTINE
# A Function written with async def , it can pause at await while it waits for an opeartion 
import asyncio
async def greet():
    await asyncio.sleep(1)
    return "Hello"
async def main():
    message=await greet()
    print(message)
asyncio.run(main())    

# EVENT LOPO : The sheduler that runs tasks and resumes them when there awaited opeartions are ready  