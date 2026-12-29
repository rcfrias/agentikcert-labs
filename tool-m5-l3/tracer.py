import json, time, uuid, contextlib
from dataclasses import dataclass, field, asdict

@dataclass
class Span:
    trace_id: str
    kind: str            # "llm" | "tool"
    name: str
    duration_ms: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    attrs: dict = field(default_factory=dict)
    error: str | None = None

class Tracer:
    def __init__(self, path="evals/traces.jsonl"):
        self.path = path

    @contextlib.contextmanager
    def span(self, trace_id, kind, name, **attrs):
        s = Span(trace_id, kind, name, attrs=attrs)
        t0 = time.perf_counter()
        try:
            yield s
        finally:
            s.duration_ms = round((time.perf_counter() - t0) * 1000, 1)
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(s), ensure_ascii=False) + "\n")
