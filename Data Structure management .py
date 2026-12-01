# Data structure is a way a program stores , organizes and update data , so it can use it efficiently 
# Data structure management means choosing a collection and using it to store , find , change or remove data 

''' TIME COMPLEXITY : it tells that how much time it took to complete the action , like how much time it taken to complete execution 
    SPACE COMPLEXITY : it means it tells how much space in memory it took for the execution 
    
    
'''
numbers=[12,23,12,3]
print(numbers[2]) 
# 12 is in 2nd index 

numbers =[34,65,34,24]
for number in numbers:
    print(numbers)
    

def find_number(numbers, target):
    for number in numbers:
        if number == target:
            return True
    return False


numbers = [10,30,50]
print(numbers[1])
numbers.append(40)
print(93 in numbers)
print(10 in numbers)
