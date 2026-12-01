import vampytest

from ..character import TouhouCharacter
from ..utils import get_touhou_character_by_system_name, touhou_character_id_listing_resolves


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    satori = get_touhou_character_by_system_name('komeiji_satori')
    
    yield (
        None,
        None,
    )
    
    yield (
        (
            10000,
        ),
        None,
    )
    
    yield (
        (
            10000,
            koishi.id,
        ),
        [
            koishi,
        ],
    )
    
    yield (
        (
            satori.id,
            koishi.id,
        ),
        [
            satori,
            koishi,
        ],
    )



@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__touhou_character_id_listing_resolves(touhou_character_id_listing):
    output = touhou_character_id_listing_resolves(touhou_character_id_listing)
    vampytest.assert_instance(output, list, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, TouhouCharacter)
    return output
