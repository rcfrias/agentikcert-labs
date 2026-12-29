def resumen(resultados):
    n = len(resultados)
    campos = resultados[0]["campos"].keys()
    return {
        "validez_primer_intento": sum(r["valido"] and r["intentos"] == 1 for r in resultados) / n,
        "validez_final": sum(r["valido"] for r in resultados) / n,
        "reintentos_medios": sum(r["intentos"] for r in resultados) / n,
        "exactitud_por_campo": {c: sum(r["campos"][c] for r in resultados) / n for c in campos},
        "exact_match": sum(r["exacto"] for r in resultados) / n,
    }
