import vampytest

from ..component_building import produce_no_match_description


def _iter_options():
    yield (
        'nyan-nyan-nyan',
        'No match.',
    )
    
    yield (
        'koish',
        (
            'No match.\n'
            '\n'
            'Close matches:\n'
            '1.: **Koishi** [Komeiji Koishi]'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_no_match_description(name):
    parts = [*produce_no_match_description(name)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
