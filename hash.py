class Nodo:
    def __init__(self,k,v):
        self.key = k
        self.value = v
        self.next = None

class HashTable:

    def __init__(self,Q):
        self.capacity = Q
        self.size = 0
        self.table = [None] * Q
    
    def func_hash(self,key):
        return hash(key) % self.capacity
    
    def insert(self, key, val):
        idx = self.func_hash(key)

        if self.table[idx] is None:
            self.table[idx] = Nodo(key, val)
            self.size = self.size + 1
        else:
            actual = self.table[idx]
            while actual:
                if actual.key == key:
                    actual.value = val
                    return
                if actual.next is None: 
                    break
                actual = actual.next
            actual.next = Nodo(key, val)
            self.size += 1
    
    def search(self, k):
        idx = self.func_hash(k)

        current = self.table[idx]
        while current:
            if current.key == k:
                return current.value
            current = current.next
        raise KeyError(k)
    
    def remove(self, key):
        idx = self.func_hash(key)

        prev = None
        current = self.table[idx]

        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.table[idx] = current.next
                self.size = self.size - 1
                return
            prev = current
            current = current.next
        
        raise KeyError(key)