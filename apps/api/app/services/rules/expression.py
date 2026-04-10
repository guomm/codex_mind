SUPPORTED_OPERATORS = {">", ">=", "<", "<=", "==", "between", "in"}


def validate_operator(operator: str) -> None:
    if operator not in SUPPORTED_OPERATORS:
        raise ValueError(f"Unsupported operator: {operator}")

