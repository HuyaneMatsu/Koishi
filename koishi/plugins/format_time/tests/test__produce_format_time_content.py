import vampytest
from hata import TIMESTAMP_STYLES, format_unix_time

from ...unit_core import date_time_to_unix_time_seconds

from ..content_building import produce_format_time_content


def _iter_options():
    unix_time = date_time_to_unix_time_seconds(2016, 5, 14, 0, 0, 0)
    
    format_0 = format_unix_time(unix_time, TIMESTAMP_STYLES.short_time)
    format_1 = format_unix_time(unix_time, TIMESTAMP_STYLES.long_time)
    format_2 = format_unix_time(unix_time, TIMESTAMP_STYLES.short_date)
    format_3 = format_unix_time(unix_time, TIMESTAMP_STYLES.long_date)
    format_4 = format_unix_time(unix_time, TIMESTAMP_STYLES.short_date_time)
    format_5 = format_unix_time(unix_time, TIMESTAMP_STYLES.long_date_time)
    format_6 = format_unix_time(unix_time, TIMESTAMP_STYLES.relative_time)
    
    yield (
        unix_time,
        date_time_to_unix_time_seconds(2016, 5, 15, 0, 0, 0),
        (
            f'### Formatting time\n'
            f'UTC 2016-05-14 00:00:00 | 1 day ago\n'
            f'### Output\n'
            f'`{format_0}` {format_0}\n'
            f'`{format_1}` {format_1}\n'
            f'`{format_2}` {format_2}\n'
            f'`{format_3}` {format_3}\n'
            f'`{format_4}` {format_4}\n'
            f'`{format_5}` {format_5}\n'
            f'`{format_6}` {format_6}'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_format_time_content(input_unix_time_seconds, current_unix_time_seconds):
    def unix_time_seconds_get_patched():
        nonlocal current_unix_time_seconds
        return current_unix_time_seconds
    
    mocked = vampytest.mock_globals(
        produce_format_time_content,
        unix_time_seconds_get = unix_time_seconds_get_patched,
    )
    
    parts = [*mocked(input_unix_time_seconds)]
    for part in parts:
        vampytest.assert_instance(part, str)
    
    return ''.join(parts)
