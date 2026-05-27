class Nodo:
     def __init__(self, val):
          self.key = val
          self.p = None
          self.right = None
          self.left = None


class Tree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        z = Nodo(val)
        y = None
        x = self.root


        while x:
            y = x
            if val < x.key:
                x = x.left
            else:
                x = x.right
        z.p = y

        if y == None:
            self.root = z
        elif val < y.key:
            y.left = z
        else:
            y.right = z

    def search(self,k):
        x = self.root
        while x and k != x.key:
            if k < x.key:
                x = x.left
            else:
                x = x.right
        return x
    
    def minimum(self,x):
        while x.left != None:
            x = x.left
        return x.key
    
    def maximum(self,x):
        while x.right != None:
            x = x.right
        return x.key
    
    def successor(self, k):
        x = self.search(k)
        if x.key == k:
            if x.right != None:
                print(x.right)
                return self.minimum(x.right)
            y = x.p
            while y != None and x == y.right:
                x = y
                y = y.p
            return y
        else:
            return None
        
    def predeccessor(self, k):
        pass

    def transplant(self,u,v):
        if u.p == None:
            self.root = v
        elif u == u.p.left:
            u.p.left = v
        else:
            u.p.right = v
        if v != None:
            v.p = u.p

    def delete(self,x):
        z = self.search(x)
        if z.key != x:
            return None
        else:
            if z.left == None:
                self.transplant(z,z.right)
            elif z.right == None:
                self.transplant(z,z.left)
            else:
                y = self.minimum(z.right)
                if y.p != z:
                    self.transplant(y,y.right)
                    y.right=z.right
                    y.right.p = y
                self.transplant(z,y)
                y.left = z.left
                y.left.p = y
    
    def imprimir(self):
        def recorrer(nodo):
                if nodo is None:
                    return "null"
                return f"{nodo.key} ( {recorrer(nodo.left)} )( {recorrer(nodo.right)} )"
        
        return recorrer(self.root)

    