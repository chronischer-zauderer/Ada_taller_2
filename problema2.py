import sys
from cola import Queue


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    q = Queue()
    out_lines = []
    for _ in range(n):
        op = next(it)
        if op == 'LLEGA':
            nombre = next(it)
            q.enqueue(nombre)
        elif op == 'ATIENDE':
            v = q.dequeue()
            if v is None:
                out_lines.append('SIN PACIENTES')
            else:
                out_lines.append(v)
        elif op == 'SIGUIENTE':
            # proteger primero si la cola está vacía (la implementación del prof no verifica)
            if hasattr(q, 'isEmpty') and q.isEmpty():
                out_lines.append('COLA VACIA')
            else:
                try:
                    v = q.first()
                except Exception:
                    v = None
                if v is None:
                    out_lines.append('COLA VACIA')
                else:
                    out_lines.append(v)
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
