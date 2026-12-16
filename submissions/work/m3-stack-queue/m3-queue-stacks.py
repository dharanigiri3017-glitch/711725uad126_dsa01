class MyQueue:
    def __init__(self):
        self.inbox = []    
        self.outbox = []   

    def push(self, x):
        self.inbox.append(x)

    def pop(self):
        self.peek()  
        return self.outbox.pop()

    def peek(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox


q = MyQueue()
q.push(1)
q.push(2)
print(q.peek())   
print(q.pop())    
print(q.empty())  

