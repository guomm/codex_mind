def diff_diagnosis_results(old: dict, new: dict) -> dict:
    return {"old": old, "new": new, "changed": old != new}

