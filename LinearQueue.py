class LinearQueue:
    def __init__(self,size):
        self.size=size
        self.items=[None]*size
        self.front=self.rear=-1

    def enqueue(self,value):
        if self.rear+1==self.size:
            print("linear queue is full")
        elif self.rear==-1:
            self.rear=self.front=0
            self.items[self.rear]=value
            print(f"{value} is enqueued")
        else:
            self.rear+=1
            self.items[self.rear]=value
            print(f"{value} is enqueued")

    def dequeue(self):
        if self.front==-1 or self.front>self.rear:
            print("Linear queue is empty")
        else:
            print(f"{self.items[self.front]} is dequeued")
            self.front+=1

Q=LinearQueue(5)
Q.dequeue()
Q.enqueue(100)
Q.enqueue(10)
Q.enqueue(70)
Q.enqueue(90)
Q.enqueue(19)
Q.enqueue(1)
Q.dequeue()
Q.dequeue()
Q.dequeue()
Q.dequeue()
Q.dequeue()
Q.dequeue()

