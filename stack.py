class Stack:
    def __init__(self,size):
        self.size=size
        self.items=[None]*size
        self.top=-1

    def push(self,value):
        if (self.top+1==self.size):
            print("stack is full")
        elif (self.top==-1):
            self.top=0
            self.items[self.top]=value
            print(f"pushed element:{self.items[self.top]}")
        else:
            self.top+=1
            self.items[self.top]=value
            print(f"pushed element:{self.items[self.top]}")

    def pop(self):
        if (self.top==-1):
            print("stack is empty")
        else:
            print(f"popped element:{self.items[self.top]}")
            self.top-=1



st=Stack(5)
st.pop()
print("--------------------------------")
st.push(10)
st.push(20)
st.push(30)
st.push(60)
st.push(100)
st.push(90)
print("--------------------------------")
st.push(300)
st.pop()
st.pop()
st.pop()
st.pop()
st.pop()
st.pop()
st.pop()
st.push(30)

