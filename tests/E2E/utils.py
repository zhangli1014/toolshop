"""Small helpers for E2E assertions."""


def round_money(value: float) -> float:
    return round(value + 1e-9, 2)
