import vampytest

from ....plugins.image_commands_actions.asset_listings.constants import ACTION_TAG_FEED, ACTION_TAG_KISS
from ....plugins.image_handling_core import ImageHandlerStatic
from ....plugins.user_settings_core import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..filtering import get_image_detail_names


def test__get_image_detail_names():
    """
    Tests whether ``get_image_detail_names`` works as intended.
    """
    chiruno_id = get_touhou_character_by_system_name('chiruno').id
    flandre_id = get_touhou_character_by_system_name('scarlet_flandre').id
    remilia_id = get_touhou_character_by_system_name('scarlet_remilia').id
    
    ACTIONS = ImageHandlerStatic(USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU, None)
    
    ACTIONS.add(
        'https://orindance.party/miaus/chiruno-feed-0000.png',
    ).with_action(
        ACTION_TAG_FEED, chiruno_id, chiruno_id,
    )
    
    ACTIONS.add(
        'https://orindance.party/miaus/flandre-remilia-kiss-0000.png',
    ).with_action(
        ACTION_TAG_KISS, flandre_id, remilia_id,
    )
    
    output = get_image_detail_names(ACTIONS)
    vampytest.assert_instance(output, set)
    vampytest.assert_eq(output, {'chiruno-feed-0000', 'flandre-remilia-kiss-0000'})
