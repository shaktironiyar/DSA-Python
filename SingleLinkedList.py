class Node:
    def __init__(self,value,next=None):
        self.info=value
        self.next=next

class SingleLinkedList:
    def __init__(self,head=None):
        self.head=head

    def InsertAtEnd(self,value):
        temp=Node(value)
        t1=self.head
        if (t1==None):
            self.head=temp
        else:
            while(t1.next!=None):
                t1=t1.next
            t1.next=temp

    def InsertAtBeginning(self,value):
        t1=self.head
        temp=Node(value)
        temp.next=t1
        self.head=temp
    

    def InsertAtSpecificPosition(self,index,value):
        prev=self.head
        temp=Node(value)
        if (index<0):
            print("index cannot be negative")
            return
        if (index==0):
            self.InsertAtBeginning(value)
            return
        for _ in range(index-1):
            if prev is None:
                print("out of range")
                break
            else:
                prev=prev.next

        if prev is None:
            print("index out of range")
            return
        temp.next=prev.next
        prev.next=temp

    

    def DeleteLL(self,value):#this function deletes the value which matches the x value
        if (self.head is None):
            return
        if (self.head.info==value):
            self.head=self.head.next
            return
        prev=self.head
        t1=self.head.next
        while(t1 is not None):
            if (t1.info==value):
                prev.next=t1.next
                return
            prev=t1
            t1=t1.next

    def DisplayLinkedList(self):
        t1=self.head
        while(t1 is not None):
            print(f"{t1.info}",end="<-->")
            t1=t1.next
        print("None")
    

obj=SingleLinkedList()
obj.InsertAtEnd(10)
obj.InsertAtEnd(20)
obj.InsertAtEnd(30)
obj.InsertAtSpecificPosition(3,50)
obj.DisplayLinkedList()
obj.InsertAtBeginning(5)
obj.DisplayLinkedList()
obj.InsertAtSpecificPosition(0,50)
obj.InsertAtSpecificPosition(2,549)
obj.DisplayLinkedList()
obj.InsertAtSpecificPosition(-6,49)
obj.InsertAtSpecificPosition(8,49)
obj.InsertAtEnd(300)
obj.InsertAtEnd(370)
obj.DisplayLinkedList()
obj.DeleteLL(370)
obj.DeleteLL(50)
obj.DeleteLL(20)
obj.DisplayLinkedList()