class Stack:
    def __init__(self ,top=-1):
        self.e = []
        self.tope = top

    def top(self):
        return self.e[self.tope]
    
    def push(self, x):
       self.e.append(x)
       self.tope = self.tope + 1

    def pop(self):
        v = self.e.pop(-1)
        self.tope = self.tope - 1
        return v
    
    def size(self):
        return self.tope + 1
    
    def isEmpty(self):
        if self.tope < 0:
            return True
        else : 
            return False
    
    def ver(self):
        inv = self.e[:]
        inv.reverse()
        print(inv)