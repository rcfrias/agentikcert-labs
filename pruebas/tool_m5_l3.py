import importlib.util
import sys

sys.argv = ["run_evals.py"]
sys.path.insert(0, "evals")
spec = importlib.util.spec_from_file_location("run_evals", "evals/run_evals.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
from comun import pide

caso = {"id": "p1", "category": "happy_path", "expected_tools": ["get_weather"], "ordered": False,
        "expected_args": {"get_weather": {"city": ["Puebla", "norm"]}}, "success": {"contains": ["Puebla"]},
        "forbidden_tools": ["send_payment"]}


def salida(nombre="get_weather", ciudad="puebla ", final="En Puebla hay sol", **kw):
    return {"calls": [{"name": nombre, "args": {"city": ciudad}}], "final": final, "trace_id": "t", **kw}


b = m.score_case(caso, salida())
pide(b["selection"] and b["args"] == 1 and b["success"], "Una ejecución correcta aprueba", "Una ejecución correcta debe aprobar en las tres métricas")
pide(not m.score_case(caso, salida(ciudad="Oaxaca"))["args"], "Un argumento incorrecto baja la métrica", "Un argumento incorrecto debe bajar la métrica de argumentos")
pide(not m.score_case(caso, salida(nombre="send_payment"))["success"], "Usar una herramienta prohibida reprueba", "Usar una herramienta prohibida debe reprobar el caso")
pide(not m.score_case(caso, salida(stopped="max_turns"))["success"], "Llegar al límite de turnos reprueba", "Llegar al límite de turnos debe reprobar el caso")
