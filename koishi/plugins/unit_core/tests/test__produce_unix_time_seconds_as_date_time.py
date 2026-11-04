import vampytest

from ..content_building import produce_unix_time_seconds_as_date_time
from ..helpers import date_time_to_unix_time_seconds


def _iter_options():
    yield (
        date_time_to_unix_time_seconds(2016, 5, 14, 4, 9, 5),
        '2016-05-14 04:09:05',
    )
    
    yield (
        date_time_to_unix_time_seconds(400, 1, 1, 0, 0, 0),
        '0400-01-01 00:00:00',
    )
    
    yield (
        date_time_to_unix_time_seconds(-4713, 11, 24, 0, 0, 0),
        '-4713-11-24 00:00:00',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_unix_time_seconds_as_date_time(unix_time_seconds):
    parts = [*produce_unix_time_seconds_as_date_time(unix_time_seconds)]
    
    for part in parts:
        vampytest.assert_instance(part, str)
    
    return ''.join(parts)
