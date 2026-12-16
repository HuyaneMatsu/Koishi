import vampytest

from ..helpers import preferred_touhou_character_id_listing_data_iter


def _iter_options():
    yield (
        None,
        [],
    )
    
    yield (
        (1).to_bytes(8, 'little'),
        [1],
    )
    
    yield (
        (1).to_bytes(8, 'little') + (3).to_bytes(8, 'little'),
        [1, 3],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data):
    output = [*preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data)]
    
    for element in output:
        vampytest.assert_instance(element, int)
    
    return output
