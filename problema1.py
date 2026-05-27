import sys
from pila import Stack


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    st = Stack()
    out_lines = []
    for _ in range(n):
        op = next(it)
        if op == 'ESCRIBIR':
            palabra = next(it)
            st.push(palabra)
        elif op == 'DESHACER':
            # usar pop del Stack, proteger si está vacía
            if hasattr(st, 'isEmpty'):
                empty = st.isEmpty()
            else:
                empty = False
            if not empty:
                try:
                    st.pop()
                except Exception:
                    pass
        elif op == 'MOSTRAR':
            # acceder a la lista interna para mostrar en orden de escritura
            lst = getattr(st, 'e', [])
            if not lst:
                out_lines.append('VACIO')
            else:
                out_lines.append(' '.join(lst))
        else:
            pass
    print('\n'.join(out_lines))


def principal():
    return main()


if __name__ == '__main__':
    # Modo interactivo si stdin es un TTY (no requiere EOF)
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
