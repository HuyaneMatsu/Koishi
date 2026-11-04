import vampytest

from ..helpers import date_time_to_unix_time_seconds, unix_times_in_second_to_relative_date_delta


def _iter_options():
    unix_time_0 = date_time_to_unix_time_seconds(6, 5, 14, 2, 0, 0)
    unix_time_1 = date_time_to_unix_time_seconds(2026, 4, 16, 4, 0, 0)
    
    yield (
        unix_time_0,
        unix_time_1,
        (True, 2019, 11, 2, 2, 0, 0),
    )
    
    
    yield (
        unix_time_1,
        unix_time_0,
        (False, 2019, 11, 2, 2, 0, 0),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__unix_times_in_second_to_relative_date_delta(unix_time_in_seconds_from, unix_time_in_seconds_to):
    output = unix_times_in_second_to_relative_date_delta(unix_time_in_seconds_from, unix_time_in_seconds_to)
    vampytest.assert_instance(output, tuple)
    return output
