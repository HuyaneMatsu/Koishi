import vampytest

from ..content_building import produce_relative_date_delta


def _iter_options():
    yield (
        (True, 1, 0, 0, 0, 0, 0),
        3,
        '1 year',
    )
    
    yield (
        (True, 10, 0, 0, 0, 0, 0),
        3,
        '10 years',
    )
    
    yield (
        (True, 0, 1, 0, 0, 0, 0),
        3,
        '1 month',
    )
    
    yield (
        (True, 0, 10, 0, 0, 0, 0),
        3,
        '10 months',
    )
    
    yield (
        (True, 0, 0, 1, 0, 0, 0),
        3,
        '1 day',
    )
    
    yield (
        (True, 0, 0, 10, 0, 0, 0),
        3,
        '10 days',
    )
    
    yield (
        (True, 0, 0, 0, 1, 0, 0),
        3,
        '1 hour',
    )
    
    yield (
        (True, 0, 0, 0, 10, 0, 0),
        3,
        '10 hours',
    )
    
    yield (
        (True, 0, 0, 0, 0, 1, 0),
        3,
        '1 minute',
    )
    
    yield (
        (True, 0, 0, 0, 0, 10, 0),
        3,
        '10 minutes',
    )
    
    yield (
        (True, 0, 0, 0, 0, 0, 1),
        3,
        '1 second',
    )
    
    yield (
        (True, 0, 0, 0, 0, 0, 10),
        3,
        '10 seconds',
    )
    
    yield (
        (True, 0, 0, 0, 0, 0, 0),
        3,
        '0 second',
    )
    
    yield (
        (True, 1, 1, 1, 1, 1, 1),
        3,
        '1 year, 1 month, 1 day',
    )
    
    yield (
        (True, 0, 1, 1, 1, 1, 1),
        3,
        '1 month, 1 day, 1 hour',
    )
    
    yield (
        (True, 1, 1, 1, 1, 1, 1),
        4,
        '1 year, 1 month, 1 day, 1 hour',
    )
    
    yield (
        (True, 1, 0, 1, 1, 1, 1),
        3,
        '1 year, 1 day',
    )
    
    yield (
        (True, 0, 0, 0, 0, 1, 1),
        3,
        '1 minute, 1 second',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_relative_date_delta(relative_date_delta, produce_largest_count):
    parts = [*produce_relative_date_delta(relative_date_delta, produce_largest_count)]
    for part in parts:
        vampytest.assert_instance(part, str)
    
    return ''.join(parts)
