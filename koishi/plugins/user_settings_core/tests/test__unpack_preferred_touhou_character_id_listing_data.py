import vampytest

from ..helpers import unpack_preferred_touhou_character_id_listing_data


def _iter_options():
    yield (
        None,
        None,
    )
    
    yield (
        (1).to_bytes(8, 'little'),
        (1,),
    )
    
    yield (
        (1).to_bytes(8, 'little') + (3).to_bytes(8, 'little'),
        (1, 3),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__unpack_preferred_touhou_character_id_listing_data(preferred_touhou_character_id_listing_data):
    output = unpack_preferred_touhou_character_id_listing_data(preferred_touhou_character_id_listing_data)
    vampytest.assert_instance(output, tuple, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, int)
    return output
