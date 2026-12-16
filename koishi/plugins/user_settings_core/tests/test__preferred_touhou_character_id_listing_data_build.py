import vampytest

from ..helpers import preferred_touhou_character_id_listing_data_build


def _iter_options():
    yield (
        [],
        None,
    )
    
    yield (
        [1],
        (1).to_bytes(8, 'little'),
    )
    
    yield (
        [1, 3],
        (1).to_bytes(8, 'little') + (3).to_bytes(8, 'little'),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing):
    output = preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing)
    vampytest.assert_instance(output, bytes, nullable = True)
    return output
