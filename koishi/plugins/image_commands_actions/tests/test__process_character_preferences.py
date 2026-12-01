import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...user_settings_core import user_settings_create_with_specification

from ..character_preference import process_character_preferences


def _iter_options():
    user_id_0 = 202309170070
    user_id_1 = 202309170071
    
    koishi_id = get_touhou_character_by_system_name('komeiji_koishi').id
    satori_id = get_touhou_character_by_system_name('komeiji_satori').id
    
    
    yield (
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (koishi_id,),
            ),
        ],
        user_id_0,
        (
            {
                koishi_id,
            },
            None,
        ),
    )

    yield (
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (koishi_id, satori_id),
            ),
        ],
        user_id_0,
        (
            {
                koishi_id,
                satori_id,
            },
            None,
        ),
    )

    yield (
        [
            
            user_settings_create_with_specification(
                user_id_1,
                preferred_touhou_character_id_listing = (koishi_id,),
            ),
        ],
        user_id_0,
        (
            None,
            {
                koishi_id,
            },
        ),
    )
    
    yield (
        [
            user_settings_create_with_specification(
                user_id_1,
                preferred_touhou_character_id_listing = (koishi_id, satori_id),
            ),
        ],
        user_id_0,
        (
            None,
            {
                koishi_id,
                satori_id,
            },
        ),
    )

    yield (
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (koishi_id, satori_id),
            ),
            user_settings_create_with_specification(
                user_id_1,
                preferred_touhou_character_id_listing = (koishi_id, satori_id),
            ),
        ],
        user_id_0,
        (
            {
                koishi_id,
                satori_id,
            },
            {
                koishi_id,
                satori_id,
            },
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__process_character_preferences(character_preferences, source_user_id):
    """
    Tests whether ``process_character_preferences`` works as intended.
    
    Parameters
    ----------
    user_settings_listing : ``list<UserSettings>``
    source_user_id : `int`
    
    Returns
    -------
    source_character_ids : `None | set<int>`
    target_character_ids : `None | set<int>`
    """
    return process_character_preferences(character_preferences, source_user_id)
