import vampytest
from hata import Component, MediaInfo, MediaItem, create_button, create_media_gallery, create_row, create_text_display

from config import FLANDRE_ID

from ..component_building import IMAGE_URL_FLANDRE_HAPPY, IMAGE_URL_ORIN_POKE, build_notification_components


def _iter_options():
    yield (
        'default',
        0,
        False,
        [
            create_text_display('Hey mister, did you forget your daily?'),
            create_media_gallery(
                MediaItem(
                    MediaInfo(
                        IMAGE_URL_ORIN_POKE,
                    ),
                ),
            ),
        ],
    )
    
    yield (
        'default',
        FLANDRE_ID,
        True,
        [
            create_text_display('Onee-sama, did you forget your daily?'),
            create_media_gallery(
                MediaItem(
                    MediaInfo(
                        IMAGE_URL_FLANDRE_HAPPY,
                    ),
                ),
            ),
            create_row(
                create_button(
                    'Go back to your basement!!',
                    custom_id = 'user_settings.notification_flags.change.2.0',
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).named_first().returning_last())
def test__build_notification_components(preferred_client_id, add_disable_notifications_button):
    output = build_notification_components(preferred_client_id, add_disable_notifications_button)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
