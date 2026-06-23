from datetime import date, timedelta


def today_plus(days: int) -> date:
    return date.today() + timedelta(days=days)
