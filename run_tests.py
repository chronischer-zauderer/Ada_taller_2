#!/usr/bin/env python3
"""Ejecuta pruebas de los cuatro problemas usando los ejemplos del enunciado."""
import importlib
import sys
from io import StringIO

tests = [
    # problema1 ejemplos
    {
        'module': 'problema1',
        'name': 'P1-Ej1',
        'input': '7\nESCRIBIR hola\nESCRIBIR mundo\nMOSTRAR\nDESHACER\nMOSTRAR\nESCRIBIR clase\nMOSTRAR\n',
        'expected': 'hola mundo\nhola\nhola clase'
    },
    {
        'module': 'problema1',
        'name': 'P1-Ej2',
        'input': '6\nMOSTRAR\nESCRIBIR datos\nDESHACER\nDESHACER\nMOSTRAR\nESCRIBIR final\n',
        'expected': 'VACIO\nVACIO'
    },
    # problema2 ejemplos
    {
        'module': 'problema2',
        'name': 'P2-Ej1',
        'input': '8\nLLEGA Ana\nLLEGA Luis\nSIGUIENTE\nATIENDE\nSIGUIENTE\nLLEGA Marta\nATIENDE\nATIENDE\n',
        'expected': 'Ana\nAna\nLuis\nLuis\nMarta'
    },
    {
        'module': 'problema2',
        'name': 'P2-Ej2',
        'input': '5\nATIENDE\nLLEGA Pedro\nATIENDE\nSIGUIENTE\nATIENDE\n',
        'expected': 'SIN PACIENTES\nPedro\nCOLA VACIA\nSIN PACIENTES'
    },
    # problema3 ejemplos
    {
        'module': 'problema3',
        'name': 'P3-Ej1',
        'input': '7\nAGREGAR rock\nAGREGAR pop\nINSERTAR 1 jazz\nMOSTRAR\nELIMINAR rock\nMOSTRAR\nAGREGAR salsa\n',
        'expected': 'rock jazz pop\njazz pop'
    },
    {
        'module': 'problema3',
        'name': 'P3-Ej2',
        'input': '6\nMOSTRAR\nAGREGAR reggaeton\nINSERTAR 5 vallenato\nMOSTRAR\nELIMINAR pop\nMOSTRAR\n',
        'expected': 'LISTA VACIA\nreggaeton vallenato\nreggaeton vallenato'
    },
    # problema4 ejemplos
    {
        'module': 'problema4',
        'name': 'P4-Ej1',
        'input': '7\nVENDER arroz 3\nVENDER leche 2\nCONSULTAR arroz\nVENDER arroz 4\nCONSULTAR arroz\nCONSULTAR pan\nTOTAL\n',
        'expected': '3\n7\n0\n9'
    },
    {
        'module': 'problema4',
        'name': 'P4-Ej2',
        'input': '6\nTOTAL\nVENDER cafe 5\nVENDER cafe 2\nVENDER azucar 1\nCONSULTAR cafe\nTOTAL\n',
        'expected': '0\n7\n8'
    }
]

def run_test(modname, input_text):
    mod = importlib.import_module(modname)
    old_stdin = sys.stdin
    old_stdout = sys.stdout
    try:
        sys.stdin = StringIO(input_text)
        out = StringIO()
        sys.stdout = out
        if hasattr(mod, 'main'):
            mod.main()
        else:
            raise RuntimeError(f"{modname} no tiene main()")
        return out.getvalue().strip()
    finally:
        sys.stdin = old_stdin
        sys.stdout = old_stdout

def main():
    failed = 0
    for t in tests:
        print(f"Running {t['name']} ({t['module']})...", end=' ')
        got = run_test(t['module'], t['input'])
        if got == t['expected']:
            print('PASS')
        else:
            failed += 1
            print('FAIL')
            print('--- Expected ---')
            print(t['expected'])
            print('--- Got ---')
            print(got)
            print('---------------')
    if failed:
        print(f"\n{failed} tests failed")
        sys.exit(1)
    else:
        print('\nAll tests passed')

if __name__ == '__main__':
    main()
