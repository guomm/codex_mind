import argparse
from datetime import date, datetime

from app.cli.commands.fetch_after_close_base import run as run_fetch_after_close_base
from app.cli.commands.fetch_evening_supplement import run as run_fetch_evening_supplement
from app.cli.commands.fetch_short_term_sentiment import run as run_fetch_short_term_sentiment
from app.cli.commands.recalculate import run as run_recalculate
from app.cli.commands.run_daily_diagnosis import run as run_daily_diagnosis


def parse_trade_date(value: str) -> date:
    if value == "today":
        return date.today()
    return datetime.strptime(value, "%Y-%m-%d").date()


def main() -> None:
    parser = argparse.ArgumentParser(prog="codex-mind-api")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for name in [
        "fetch-after-close-base",
        "fetch-short-term-sentiment",
        "fetch-evening-supplement",
        "run-daily-diagnosis",
    ]:
        command_parser = subparsers.add_parser(name)
        command_parser.add_argument("--trade-date", default="today")

    recalculate_parser = subparsers.add_parser("recalculate")
    recalculate_parser.add_argument("--start-date", required=True)
    recalculate_parser.add_argument("--end-date", required=True)

    args = parser.parse_args()

    if args.command == "fetch-after-close-base":
        run_fetch_after_close_base(parse_trade_date(args.trade_date))
    elif args.command == "fetch-short-term-sentiment":
        run_fetch_short_term_sentiment(parse_trade_date(args.trade_date))
    elif args.command == "fetch-evening-supplement":
        run_fetch_evening_supplement(parse_trade_date(args.trade_date))
    elif args.command == "run-daily-diagnosis":
        run_daily_diagnosis(parse_trade_date(args.trade_date))
    elif args.command == "recalculate":
        run_recalculate(parse_trade_date(args.start_date), parse_trade_date(args.end_date))
    else:
        parser.error(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()

