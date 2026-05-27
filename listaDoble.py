class Nodo:
    def __init__(self,k):
        self.key = k
        self.next = None
        self.prev = None

class DoubleLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_begin(self,x):
        n = Nodo(x)
        n.next = self.head
        self.head = n

    def insert_at_end(self,x):
        pass

    def delete_from_begin(self):
        if self.head is None:
            return "Vacia"
        self.head = self.head.next

    def delete_from_end(self):
        pass

    def print_list(self):
        t = self.head
        while t:
            print(t.key,end=' <-> ')
            t = t.next
        print(None)

    def search(self, x):
        current = self.head
        pos = 0
        while current:
            if current.key == x:
                return current
            current = current.next
            pos = pos + 1
        return None
    
    def succesor(self,x):
        n = self.search(x)
        if n != None:
            return n.next.key
        return "no existe"
    
    def predeccesor(self,x):
        n = self.search(x)
        if n != None:
            return n.prev.key
        return "no existe"