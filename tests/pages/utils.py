"""Parsing helpers shared by the page objects."""
import re

_AMOUNT = re.compile(r"\$?\s*([0-9][0-9,]*(?:\.[0-9]+)?)")


def parse_money(text: str) -> float:
    """Return the first amount found in ``text`` as a float.

    The leading "$" is optional, because the site sometimes renders the
    currency symbol in a separate element from the number.
    Example: "$1,234.50 per hour" or "1,234.50" -> 1234.5
    Raises ValueError when no amount is present.
    """
    match = _AMOUNT.search(text or "")
    if not match:
        raise ValueError(f"No amount found in: {text!r}")
    return float(match.group(1).replace(",", ""))
