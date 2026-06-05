"""Small demo: create a datetime, format it, and strictly validate via regex.

This example shows:
- constructing a `datetime.datetime`
- formatting it with `strftime` to `YYYY-MM-DD HH:MM:SS`
- a strict regex that enforces digit counts and valid ranges for
  year/month/day/hour/minute/second
- an additional sanity check using `datetime.strptime` to ensure
  the date is actually valid (e.g. rejects Feb 29 on non-leap years)
"""

import re
from datetime import datetime


STRICT_DT_RE = re.compile(
	r'^(?P<year>\d{4})-(?P<month>0[1-9]|1[0-2])-(?P<day>0[1-9]|[12]\d|3[01])\s'
	r'(?P<hour>[01]\d|2[0-3]):(?P<minute>[0-5]\d):(?P<second>[0-5]\d)$'
)


def is_strict_format(s: str) -> bool:
	"""Return True if string strictly matches the datetime pattern.

	This checks formatting and reasonable numeric ranges but does not
	by itself guarantee the date exists (e.g. '2021-02-29' will match
	the regex even though it's not a valid date). Use `validate_dt`
	for full validation.
	"""
	return bool(STRICT_DT_RE.fullmatch(s))


def validate_dt(s: str) -> bool:
	"""Validate the string both by regex and by parsing with datetime.

	Parsing with `datetime.strptime` ensures that month/day combos
	and leap years are handled correctly.
	"""
	if not is_strict_format(s):
		return False
	try:
		datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
		return True
	except ValueError:
		return False


def demo():
	dt = datetime(2026, 5, 16, 13, 45, 30)
	s = dt.strftime("%Y-%m-%d %H:%M:%S")
	print("Formatted:", s)
	print("Regex strict format check:", is_strict_format(s))
	print("Full validation (regex + parse):", validate_dt(s))

	# Example of a string that superficially fits format but is invalid
	bad = "2021-02-29 12:00:00"  # 2021 is not a leap year
	print("\nBad example:", bad)
	print("Regex strict format check:", is_strict_format(bad))
	print("Full validation (regex + parse):", validate_dt(bad))


if __name__ == "__main__":
	demo()

