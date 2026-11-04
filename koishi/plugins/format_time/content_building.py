__all__ = ()

from hata import TIMESTAMP_STYLES, format_unix_time

from ...bot_utils.time import unix_time_seconds_get

from ..unit_core import (
    produce_relative_date_delta, produce_unix_time_seconds_as_date_time, unix_times_in_second_to_relative_date_delta
)


FORMAT_STYLES = (
    TIMESTAMP_STYLES.short_time,
    TIMESTAMP_STYLES.long_time,
    TIMESTAMP_STYLES.short_date,
    TIMESTAMP_STYLES.long_date,
    TIMESTAMP_STYLES.short_date_time,
    TIMESTAMP_STYLES.long_date_time,
    TIMESTAMP_STYLES.relative_time,
)


def produce_format_time_content(unix_time_seconds):
    """
    Builds format time response components.
    
    This function is an iterable generator.
    
    Parameters
    ----------
    unix_time_seconds : `int`
        Unix time in seconds.
    
    Yields
    ------
    part : `str`
    """
    yield '### Formatting time\nUTC '
    yield from produce_unix_time_seconds_as_date_time(unix_time_seconds)
    yield ' | '
    date_time_delta = unix_times_in_second_to_relative_date_delta(unix_time_seconds_get(), unix_time_seconds)
    yield from produce_relative_date_delta(date_time_delta)
    yield ' '
    yield ('from now' if date_time_delta[0] else 'ago')
    yield '\n### Output'
    
    for format_style in FORMAT_STYLES:
        formatted = format_unix_time(unix_time_seconds, format_style)
        yield '\n`'
        yield formatted
        yield '` '
        yield formatted
