import vampytest

from ..helpers import parse_flags_raw


def _iter_options():
    yield (
        (
            'hey\n'
            'mister'
        ),
        0,
    )
    
    yield (
        (
            '0'
        ),
        1 << 0,
    )
    
    yield (
        (
            '0hey\n'
            'mister'
        ),
        1 << 0,
    )
    
    yield (
        (
            '0\n'
            'mister'
        ),
        1 << 0,
    )
    
    yield (
        (
            '14'
        ),
        1 << 14,
    )
    
    yield (
        (
            '1\n'
            '14'
        ),
        (1 << 1) | (1 << 14),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__parse_flags_raw(flags_raw):
    output = parse_flags_raw(flags_raw)
    vampytest.assert_instance(output, int)
    return output
