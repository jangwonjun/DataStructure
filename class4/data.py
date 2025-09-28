'''
Node 는 한방향으로만 연결이 됨!
Head Pointer가 존재함.

Traverse one way only -> 순회는 한방향으로만 이루어짐
Insert/Delete O(1) -> 다만, 포인터를 알때, Search 0(n)

'''

#Linked List class 구성
class ListNode():
    def __init__(self, newItem, nextNode : 'ListNode'):
        self.item = newItem
        self.next = nextNode

#Head Node
#첫번째 노드에 들어갈꺼를 나타냄.

head = ListNode(10, None)
head.next = ListNode(17, None)

#Dummy Head를 이용해서 분기문을 삭제해보자!

class LinkedListBasic:
    def __init__(self):
        self.__head = ListNode('dummy', None)
        self.__numItems = 0

    def insert(self, i:int, newItem):
        if i >= 0 and i <= self.__numItems:
            prev = self.__getNode(i-1)
            newNode = ListNode(x, prev.next)
            prev.next = newNode
            self.__numItems += 1

        else:
            print("index", i, ": out of bound in insert()")


    def __getNode(self, i:int) -> ListNode:
        curr = self.__head
        for index in range(i+1):
            curr = curr.next
        return curr

    def append(self, newItem):
        prev = self.__getNode(self.__numItems - 1)
        newNode = 
    
    def pop(self, i):
        if(i>0 and i <= self.__numItems-1):
            prev = self.__getNode(i-1)
            curr = prev.next
            prev.next = curr.next
            retItem = curr.item
            self.__numItems -= 1
            return retItem

        else:
            return None 

    def __findNode(self, x) -> (ListNode, ListNode):
        prev = self.__head
        curr = prev.next

        while curr != None:
            if curr.item == x:
                return (prev, curr)
            else 
                prev = curr
                curr = curr.next
        return (None, None)
    
    def remove(self, x):
        (prev, curr) = self.__findNode(x)
        if curr != None:
            prev.enxt = curr.next
            self.__numItems -= 1
            return x

        else:
            return None


#Doubly Linked List in Python

class BidirectNode:
    def __init__(self, newItem, prevNode:'BidirectNode', nextnode:'BidirectNode'):
        self.item = newItem
        self.prev = prevNode
        self.next = nextNode