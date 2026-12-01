import vampytest

from ..helpers import pack_preferred_touhou_character_id_listing


def _iter_options():
    yield (
        None,
        None,
    )
    
    yield (
        (1,),
        (1).to_bytes(8, 'little'),
    )
    
    yield (
        (1, 3),
        (1).to_bytes(8, 'little') + (3).to_bytes(8, 'little'),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__pack_preferred_touhou_character_id_listing(preferred_touhou_character_id_listing):
    output = pack_preferred_touhou_character_id_listing(preferred_touhou_character_id_listing)
    vampytest.assert_instance(output, bytes, nullable = True)
    return output
