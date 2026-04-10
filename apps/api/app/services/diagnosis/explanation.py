def build_explanation_payload(*, module_name: str, conclusion_field: str) -> dict:
    return {"module_name": module_name, "conclusion_field": conclusion_field}

