import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...user_settings_core import user_settings_create_with_specification

from ..helpers import auto_complete_touhou_character_name_for_users_user_settings_suggestions_get


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    satori = get_touhou_character_by_system_name('komeiji_satori')
    
    yield (
        202611220010,
        None,
        None,
        None,
    )
    
    yield (
        202611220011,
        (koishi.id, satori.id),
        None,
        ['Komeiji Koishi', 'Komeiji Satori'],
    )
    
    yield (
        202611220012,
        None,
        'koishi',
        None,
    )
    
    yield (
        202611220013,
        (koishi.id, satori.id),
        'koishi',
        ['Komeiji Koishi'],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
async def auto_complete_touhou_character_name_for_users_user_settings_suggestions_get(
    user_id, preferred_touhou_character_id_listing, value
):
    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = preferred_touhou_character_id_listing,
    )
    
    async def user_settings_get__patched(input_user_id):
        nonlocal user_settings
        return user_settings
    
    mocked = vampytest.mock_globals(
        auto_complete_touhou_character_name_for_users_user_settings_suggestions_get,
        user_settings_get = user_settings_get__patched,
    )
    output = await mocked(user_id, value)
    
    vampytest.assert_instance(output, list, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, str)
    
    return output
