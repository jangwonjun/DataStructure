
'''
Array List Vs Linked List
singly circular doubly circular Doubly 

Array -> Speed 
Lists -> Flexibility 

[Array]
Random access via index O(1) -> 주소값을 알고 있으면, 연산 한번이면 충분함!

Insert and Delete -> O(n)

Access, Traversal(순회), inserion, Deletion -> ATID! 

Dynamic Resizing in Python List

'''

import numpy as np 
import time

n = 10**3
lst = list(range(n))
arr = np.arange(n)

start = time.time()
sum(lst)
print("List sum : ", time.time() - start)

start = time.time()
np.sum(lst)
print("List sum : ", time.time() - start)

 
insert(i,x) #X를 리스트의 i번 원소로 삽입한다.
append(x)
pop(i)
remove(x)
index(x)
clear()
count(x)
extend(a)
copy()
reverse()
sort()


