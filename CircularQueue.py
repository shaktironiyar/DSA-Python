class CircularQueue:
    def __init__(self,size):
        self.size=size
        self.items=[None]*size
        self.front=self.rear=-1

    def enqueue(self,value):
        if ((self.rear+1)%self.size==self.front):
            print("queue is full")
        elif self.front==-1:
            self.rear=self.front=0
            self.items[self.rear]=value
            print(f"{value} is enqueued")
        else:
            self.rear=(self.rear+1)%self.size
            self.items[self.rear]=value
            print(f"{value} is enqueued")

    def dequeue(self):
        if (self.front==-1):
            print("queue is empty")
        elif self.front==self.rear:
            print(f"{self.items[self.front]} is dequeued")
            self.front=self.rear=-1
        else:
            print(f"{self.items[self.front]} is dequeued")
            self.front=(self.front+1)%self.size

cq=CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(130)
cq.enqueue(50)
cq.dequeue()
cq.enqueue(110)
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()