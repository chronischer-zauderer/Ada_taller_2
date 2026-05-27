import sys
from hash import HashTable


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    hm = HashTable(1031)
    out_lines = []
    for _ in range(n):
        op = next(it)
        if op == 'VENDER':
            producto = next(it)
            cantidad = int(next(it))
            try:
                v = hm.search(producto)
                hm.insert(producto, v + cantidad)
            except KeyError:
                hm.insert(producto, cantidad)
        elif op == 'CONSULTAR':
            producto = next(it)
            try:
                out_lines.append(str(hm.search(producto)))
            except KeyError:
                out_lines.append('0')
        elif op == 'TOTAL':
            s = 0
            for b in hm.table:
                cur = b
                while cur:
                    s += cur.value
                    cur = cur.next
            out_lines.append(str(s))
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
