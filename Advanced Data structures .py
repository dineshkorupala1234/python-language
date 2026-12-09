# Advanced Data structures are the tools for organise and working with the data efficiently , pythons heapq and the collections module provide several usefull ones 
# Each tool is desgined for particular task 

''' HEAPQ : it changes a normal list in to heapq , it considers the smallest value in the list as 0 index and we can access it fastly 
'''
import heapq
nums = [5,1,3,5,8,]
heapq.heapify(nums)
print(heapq.heappop(nums))
# it returns smallest value 1 

''' Default dict : Normally if we access a key which is not there in dictionary it tells KEYERROR , but if there is no key in default key it will create one default value 
'''
from collections import Counter
words=["apple","banana","apple","banana","apple"]
counts=Counter(words)
print(counts.most_common(3))
# Items ni group cheyadaniki , error checks lekunda code rayadanii edi use avthadi 

#COUNTER
# It counts how many times each value appears 
from collections import Counter
counts = Counter(["white","black","white","white","black"])
print(counts)

#ORDERED DICT
# Python lo collections module nundi voche oka special dictionary , edi keys ni manam insert chesina order ni gurtupetkuntadi , 
# and ah order ni easy ga marchadaniki special methods ni istundi 
from collections import OrderedDict
item = OrderedDict()
item["first"] =1
item["second"] =2
print(list(item)) 
 
#PRIORITY QUEUE
''' E queue lo prati element ki oka priority untadi , deentlo manam ye order insert chesna kuda highest priority una element ni mundu baitki vostadi 
'''
import heapq
jobs = []
heapq.heappush(jobs,(2,"send the email"))
heapq.heappush(jobs,(1,"fix the urgent bugg"))
print(heapq.heappop(jobs))


