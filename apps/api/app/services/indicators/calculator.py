from datetime import date


class IndicatorCalculator:
    """Calculates derived indicators consumed by the rule engine."""

    def calculate_for_trade_date(self, trade_date: date, diagnosis_run_id: int = 0) -> None:
        raise NotImplementedError("indicator calculation is not implemented yet")

