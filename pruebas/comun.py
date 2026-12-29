"""Ayudas para las pruebas: cada resultado se imprime para que check.py lo lea."""


def pide(ok, si_bien, si_mal):
    print(f"[OK] {si_bien}" if ok else f"[MAL] {si_mal}", flush=True)
    return bool(ok)
