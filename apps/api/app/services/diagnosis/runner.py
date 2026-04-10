from datetime import date


class DiagnosisRunner:
    """Runs daily diagnosis and manual recalculation workflows."""

    def run_daily(self, trade_date: date) -> None:
        raise NotImplementedError("daily diagnosis is not implemented yet")

    def recalculate(self, start_date: date, end_date: date) -> None:
        raise NotImplementedError("manual recalculation is not implemented yet")

