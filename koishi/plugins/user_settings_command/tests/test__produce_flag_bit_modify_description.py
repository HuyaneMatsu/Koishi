import vampytest

from ..content_building import produce_flag_bit_modify_description


def _iter_options():
    yield (
        'Nyan',
        1,
        0,
        'Nyan: true -> false',
    )
    
    yield (
        'Nyan',
        0,
        1,
        'Nyan: false -> true',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_flag_bit_modify_description(option_display_name, previous, new):
    parts = [*produce_flag_bit_modify_description(option_display_name, previous, new)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
