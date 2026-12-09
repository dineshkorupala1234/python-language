'''  PERFORMANCE OPTIMIZATION : 
  It means improving the programs speed or reducing its memory use while keeping it correct
  First measures where the program spends time , and improves the slow part 
'''
# TIMEIT
# Used to measure execution time of small accurately 
import timeit
loop_time=timeit.timeit(
  "total = sum(range(1000))",
  number= 10-000,
)
print(loop_time)
print(timeit.timeit("sum(range(1000))", number=10_000))
# use timeit for small repeatable opeartions 
# it is not suitable for big tasks and that depends on outside things like internet or hard drive 

# CPROFILE
# It is used to find where a program spends time 
# cprofile records the function call and the time spent on them 

import cProfile
profiler = cProfile.Profile()
profiler.enable()
profiler.disable()
profiler.print_stats(sort="cumulative")
# This prints the report when the script finishes , -s cumulative sorts finishes by total time spent in them and functions they call 

# NCALLS - NUMBER OF CALLS 
# it counts how many times a specific function ran , it NCALLS will be 500 

# TOTTIME
#The time spent indside that function excluding time in functions it called 

import cProfile

def work():
    for _ in range(1000):
        sum(range(100))
profiler=cProfile.Profile()
profiler.enable()
work()
profiler.disable()
profiler.print_stats(sort="tottime") 

'''Profiling and optimization
-- profiling means collectiing the performance data to identify where the time or other sources are going 
-- Optimization means changing the program to improve a measureable outcome , such as runtime or memory use  
'''
