# run_batch.py
import json
from collections import Counter
from extractor import extraer, SYSTEM_PROMPT

def main(path='correos.jsonl'):
    resultados = []
    with open(path, encoding='utf-8') as f:
        for linea in f:
            correo = json.loads(linea)['texto']
            resultados.append(extraer(correo, SYSTEM_PROMPT))

    total = len(resultados)
    validos = [r for r in resultados if r['ok']]
    primer_intento = [r for r in validos if r['intentos'] == 1]
    dist_intentos = Counter(r['intentos'] for r in resultados)

    print(f'Total correos:              {total}')
    print(f'Válidos (final):            {len(validos)/total:.1%}')
    print(f'Válidos al primer intento:  {len(primer_intento)/total:.1%}')
    print(f'Distribución de intentos:   {dict(dist_intentos)}')
    for i, r in enumerate(resultados):
        if not r['ok']:
            print(f'  [FALLO] correo {i}: {r["error"][:120]}')

    with open('resultados.jsonl', 'w', encoding='utf-8') as out:
        for r in resultados:
            out.write(json.dumps(r, ensure_ascii=False) + '\n')

if __name__ == '__main__':
    main()
