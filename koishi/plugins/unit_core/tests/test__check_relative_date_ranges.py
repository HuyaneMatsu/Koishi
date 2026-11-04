import vampytest

from ..helpers import check_relative_date_ranges


def _iter_options():
    yield 0, 0, 0, 0, 0, 0, False
    
    yield 100, 0, 0, 0, 0, 0, False
    yield 101, 0, 0, 0, 0, 0, True
    
    yield 0, 11, 0, 0, 0, 0, False
    yield 0, 12, 0, 0, 0, 0, True
    
    yield 0, 0, 30, 0, 0, 0, False
    yield 0, 0, 31, 0, 0, 0, True
    
    yield 0, 0, 0, 23, 0, 0, False
    yield 0, 0, 0, 24, 0, 0, True
    
    yield 0, 0, 0, 0, 59, 0, False
    yield 0, 0, 0, 0, 60, 0, True
    
    yield 0, 0, 0, 0, 0, 59, False
    yield 0, 0, 0, 0, 0, 60, True


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__check_relative_date_ranges(years, months, days, hours, minutes, seconds):
    error_message = check_relative_date_ranges(years, months, days, hours, minutes, seconds)
    vampytest.assert_instance(error_message, str, nullable = True)
    return (error_message is not None)
