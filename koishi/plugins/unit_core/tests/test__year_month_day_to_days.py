import vampytest

from ..helpers import year_month_day_to_days


def _iter_options():
    yield 0, 1, 1, -365
    yield 1, 1, 1, 1
    yield 1, 2, 1, 32
    yield 1, 1, 2, 2
    yield 2, 1, 1, 365 + 1
    yield 5, 1, 1, 4 * 365 + 2


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__year_month_day_to_days(year, month, day):
    output = year_month_day_to_days(year, month, day)
    vampytest.assert_instance(output, int)
    return output
