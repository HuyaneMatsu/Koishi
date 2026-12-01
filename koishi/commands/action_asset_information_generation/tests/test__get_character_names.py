import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..building import _get_character_names


def _iter_options():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    
    yield None, None
    yield (ran_id,), ('Yakumo Ran',)
    yield (ran_id, yukari_id), ('Yakumo Ran', 'Yakumo Yukari')


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test_get_character_names(touhou_character_id_listing):
    output = _get_character_names(touhou_character_id_listing)
    
    vampytest.assert_instance(output, tuple, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, str)
    
    return output
