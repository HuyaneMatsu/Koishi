import vampytest

from ..helpers import date_time_to_unix_time_seconds


def _iter_options():
    yield 1970, 1, 1, 0, 0, 0, 0
    yield 2016, 5, 14, 4, 9, 5, 1463198945
    yield 400, 1, 1, 0, 0, 0, -49544438400


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__date_time_to_unix_time_seconds(year, month, day, hour, minute, second):
    output = date_time_to_unix_time_seconds(year, month, day, hour, minute, second)
    vampytest.assert_instance(output, int)
    return output
