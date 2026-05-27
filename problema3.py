import sys
from listaSimple import Nodo


class ListaUsandoNodo:
    # Implementación de lista usando el Nodo proporcionado por el profesor
    def __init__(self):
        self.cabeza = None
        self._size = 0

    def agregar(self, val):
        n = Nodo(val)
        if self.cabeza is None:
            self.cabeza = n
        else:
            cur = self.cabeza
            while cur.next:
                cur = cur.next
            cur.next = n
        self._size += 1

    def insertar_en(self, pos, val):
        if pos <= 0 or self.cabeza is None:
            n = Nodo(val)
            n.next = self.cabeza
            self.cabeza = n
            self._size += 1
            return
        if pos >= self._size:
            self.agregar(val)
            return
        prev = None
        cur = self.cabeza
        idx = 0
        while cur and idx < pos:
            prev = cur
            cur = cur.next
            idx += 1
        n = Nodo(val)
        prev.next = n
        n.next = cur
        self._size += 1

    def eliminar_primera(self, val):
        prev = None
        cur = self.cabeza
        while cur:
            if getattr(cur, 'val', None) == val or getattr(cur, 'key', None) == val:
                if prev is None:
                    self.cabeza = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def a_lista(self):
        res = []
        cur = self.cabeza
        while cur:
            if hasattr(cur, 'val'):
                res.append(cur.val)
            else:
                res.append(cur.key)
            cur = cur.next
        return res


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    lst = ListaUsandoNodo()
    out_lines = []
    for _ in range(n):
        op = next(it)
        if op == 'AGREGAR':
            cancion = next(it)
            lst.agregar(cancion)
        elif op == 'INSERTAR':
            pos = int(next(it))
            cancion = next(it)
            lst.insertar_en(pos, cancion)
        elif op == 'ELIMINAR':
            cancion = next(it)
            lst.eliminar_primera(cancion)
        elif op == 'MOSTRAR':
            arr = lst.a_lista()
            if not arr:
                out_lines.append('LISTA VACIA')
            else:
                out_lines.append(' '.join(arr))
        else:
            pass
    print('\n'.join(out_lines))


def principal():
    return main()


if __name__ == '__main__':
    if sys.stdin.isatty():
        try:
            n = int(input('Ingrese N: ').strip())
        except Exception:
            print('Entrada inválida para N')
            sys.exit(1)
        lines = []
        print(f'Ingrese {n} líneas de operaciones:')
        for _ in range(n):
            try:
                lines.append(input())
            except EOFError:
                lines.append('')
        from io import StringIO
        sys.stdin = StringIO(str(n) + '\n' + '\n'.join(lines) + '\n')
        main()
    else:
        main()
