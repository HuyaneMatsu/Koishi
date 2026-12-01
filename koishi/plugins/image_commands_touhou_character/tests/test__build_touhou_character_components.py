import vampytest
from hata import Component, MediaInfo, MediaItem, create_button, create_media_gallery, create_row, create_text_display

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_handling_core import ImageDetailProvided

from ..component_building import build_touhou_character_components
from ..constants import EMOJI_NEW


def _iter_options():
    url = 'https://orindance.party/nyan.png'
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    user_id = 202611280000
    
    yield (
        user_id,
        koishi,
        ImageDetailProvided(url).with_provider('Danbooru'),
        [
            create_text_display('Komeiji Koishi'),
            create_media_gallery(
                MediaItem(
                    MediaInfo(
                        url,
                    ),
                ),
            ),
            create_text_display('-# Image provided by Danbooru.'),
            create_row(
                create_button(
                    None, 
                    EMOJI_NEW,
                    custom_id = f'touhou_character.{user_id:x}.{koishi.id:x}',
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_touhou_character_components(user_id, touhou_character, image_detail):
    output = build_touhou_character_components(user_id, touhou_character, image_detail)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
