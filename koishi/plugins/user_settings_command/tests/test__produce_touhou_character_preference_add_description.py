import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...user_settings_core import preferred_touhou_character_id_listing_data_build

from ..content_building import produce_touhou_character_preference_add_description


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    satori = get_touhou_character_by_system_name('komeiji_satori')
    
    yield (
        preferred_touhou_character_id_listing_data_build([koishi.id, satori.id]),
        None,
        'Touhou character preference: Komeiji Koishi, Komeiji Satori -> \\*none\\*',
    )
    
    yield (
        None,
        preferred_touhou_character_id_listing_data_build([koishi.id, satori.id]),
        'Touhou character preference: \\*none\\* -> Komeiji Koishi, Komeiji Satori',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_touhou_character_preference_add_description(
    touhou_character_id_listing_previous, touhou_character_id_listing_new
):
    parts = [*produce_touhou_character_preference_add_description(
        touhou_character_id_listing_previous, touhou_character_id_listing_new
    )]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
