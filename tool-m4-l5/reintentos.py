import time, random
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutTimeout

class ErrorTransitorio(Exception): pass
class ErrorPermanente(Exception): pass

_pool = ThreadPoolExecutor(max_workers=4)

def ejecutar_con_reintentos(fn, args, intentos=3, timeout_s=5):
    for i in range(intentos):
        futuro = _pool.submit(fn, args)
        try:
            return {"estado": "ok", "datos": futuro.result(timeout=timeout_s)}
        except (FutTimeout, ErrorTransitorio) as e:
            if i == intentos - 1:
                return {"estado": "error", "tipo": "transitorio", "detalle": str(e) or "timeout"}
            time.sleep((2 ** i) + random.random())
        except ErrorPermanente as e:
            return {"estado": "error", "tipo": "permanente", "detalle": str(e)}
