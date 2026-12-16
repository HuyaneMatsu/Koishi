import vampytest
from hata import Component, create_text_display

from ...user_settings_core import (
    USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NAME_TOUHOU, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
    user_settings_create_with_specification
)

from ..component_building import build_user_settings_components


def _iter_options():
    user_id = 202605040000
    
    user_settings = user_settings_create_with_specification(
        user_id,
        feature_market_place_inbox = 0,
        notification_adventure_action = 0,
        notification_adventure_recovery_over = 0,
        notification_daily_by_waifu = 0,
        notification_daily_reminder = 0,
        notification_gift = 0,
        notification_market_place_item_finalisation = 0,
        notification_proposal = 0,
        notification_vote = 0,
        preferred_client_id = 202605040001,
        preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
    )
    
    yield (
        'default',
        user_settings,
        0,
        True,
        [
            create_text_display(
                '### Features\n'
                '- market-place inbox: false'
            ),
            create_text_display(
                '### Notifications\n'
                '- adventure action: false\n'
                '- adventure recovery over: false\n'
                '- daily by waifu: false\n'
                '- daily reminder: false\n'
                '- gift: false\n'
                '- market-place item finalisation: false\n'
                '- proposal: false\n'
                '- vote: false'
            ),
            create_text_display(
                '### Notification acknowledgements\n'
                '- adventure action: false\n'
                '- adventure recovery over: false\n'
                '- daily by waifu: false\n'
                '- daily reminder: false\n'
                '- gift: false\n'
                '- market-place item finalisation: false\n'
                '- proposal: false\n'
                '- vote: false'
            ),
            create_text_display(
                f'### Other preferences\n'
                f'- preferred client: \\*none\\*\n'
                f'- preferred image source: {USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NAME_TOUHOU!s}\n'
                f'- preferred touhou characters: \\*none\\*'
            ),
            create_text_display(
                f'### Inventory configuration\n'
                f'- sort by: \\*none\\*\n'
                f'- sort order: \\*none\\*'
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).named_first().returning_last())
def test__build_user_settings_components(user_settings, guild_id, allow_feature_flags):
    output = build_user_settings_components(user_settings, guild_id, allow_feature_flags)
    
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    
    return output
