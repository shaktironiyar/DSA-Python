class Node:
    def __init__(self,value=None):
        self.data=value
        self.next=None
        self.prev=None

class DoublyLL:
    def __init__(self):
        self.head=None

    def InsertAtEnd(self,value):
        temp=Node(value)

        if (self.head==None):
            self.head=temp
            return

        t1=self.head
        while(t1.next!=None):
            t1=t1.next
        t1.next=temp
        temp.prev=t1

    def InsertAtBeginning(self,value):
        temp=Node(value)
        if (self.head==None):
            self.head=temp
            return
        temp.next=self.head
        self.head.prev=temp
        self.head=temp
        

    def InsertAfterValue(self,value,x):
        t1=self.head
        while t1 is not None:
            if t1.data==x:
                temp=Node(value)
                temp.next=t1.next
                if t1.next is not None:
                    t1.next.prev=temp
                t1.next=temp
                temp.prev=t1
                return True
            else:
                t1=t1.next
        return False

    def deleteLL(self, value):
        t1 = self.head
        while t1 is not None:
            if t1.data == value:
                if t1.prev is not None:
                    t1.prev.next = t1.next
                else:
                    self.head = t1.next      
                if t1.next is not None:
                    t1.next.prev = t1.prev
                return True
            t1 = t1.next
        return False
        

    def PrintLL(self):
        t1=self.head
        while(t1 is not None):
            print(f"{t1.data}",end=" <--> ")
            t1=t1.next
        print("None")

obj=DoublyLL()
obj.InsertAtEnd(10)
obj.InsertAtEnd(20)
obj.InsertAtEnd(30)
obj.PrintLL()
obj.InsertAtBeginning(59)
obj.PrintLL()
obj.InsertAfterValue(20,67)
obj.PrintLL()
obj.InsertAfterValue(67,30)
obj.InsertAfterValue(500,67)
obj.PrintLL()
obj.deleteLL(59)
obj.deleteLL(20)
obj.deleteLL(67)
obj.PrintLL()








