import vampytest

from ..helpers import date_time_to_unix_time_seconds, unix_time_seconds_add_relative_date_delta


def _iter_options():
    unix_time_0 = date_time_to_unix_time_seconds(6, 5, 14, 2, 0, 0)
    unix_time_1 = date_time_to_unix_time_seconds(2026, 4, 16, 4, 0, 0)
    
    yield (
        unix_time_0,
        (True, 2019, 11, 2, 2, 0, 0),
        unix_time_1,
    )
    
    
    yield (
        unix_time_1,
        (False, 2019, 11, 2, 2, 0, 0),
        unix_time_0,
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__unix_time_seconds_add_relative_date_delta(unix_time_seconds, relative_date_delta):
    output = unix_time_seconds_add_relative_date_delta(unix_time_seconds, relative_date_delta)
    vampytest.assert_instance(output, int)
    return output
