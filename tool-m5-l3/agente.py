def run_agent(user_input, tracer, max_turns=8):
    trace_id = uuid.uuid4().hex
    messages = [{"role": "user", "content": user_input}]
    calls = []
    for turn in range(max_turns):
        with tracer.span(trace_id, "llm", "model_call", turn=turn) as s:
            resp = call_model(messages, TOOLS)
            s.input_tokens = resp.usage.input_tokens
            s.output_tokens = resp.usage.output_tokens
        if not resp.tool_calls:
            return {"trace_id": trace_id, "final": resp.text, "calls": calls}
        messages.append(resp.as_message())
        for tc in resp.tool_calls:
            calls.append({"name": tc.name, "args": tc.args})
            with tracer.span(trace_id, "tool", tc.name, args=tc.args) as s:
                try:
                    result = execute_tool(tc.name, tc.args)  # valida antes de ejecutar
                except Exception as e:
                    s.error = repr(e)
                    result = {"error": str(e)}
                s.attrs["result_chars"] = len(str(result))
            messages.append(tool_result_message(tc.id, result))
    return {"trace_id": trace_id, "final": None, "calls": calls, "stopped": "max_turns"}
