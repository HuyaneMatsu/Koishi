import vampytest

from ..helpers import year_is_leap


def _iter_options():
    yield 0, True
    yield 4, True
    yield 100, False
    yield 104, True
    yield 400, True


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__year_is_leap(year):
    output = year_is_leap(year)
    vampytest.assert_instance(output, bool)
    return output
