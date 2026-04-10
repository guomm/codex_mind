from datetime import date


class DataFetchOrchestrator:
    """Coordinates source adapters and persistence for scheduled data tasks."""

    def fetch_after_close_base(self, trade_date: date) -> None:
        raise NotImplementedError("after-close base fetch is not implemented yet")

    def fetch_short_term_sentiment(self, trade_date: date) -> None:
        raise NotImplementedError("short-term sentiment fetch is not implemented yet")

    def fetch_evening_supplement(self, trade_date: date) -> None:
        raise NotImplementedError("evening supplement fetch is not implemented yet")

