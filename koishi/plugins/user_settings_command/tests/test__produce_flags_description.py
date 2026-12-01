import vampytest

from ...user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_PAIRS, user_settings_create_with_specification

from ..content_building import produce_flags_description


def _iter_options():
    user_id = 202510080000
    
    user_settings = user_settings_create_with_specification(
        user_id,
        notification_adventure_action = 1,
        notification_adventure_recovery_over = 1,
        notification_daily_by_waifu = 1,
        notification_daily_reminder = 0,
        notification_gift = 0,
        notification_market_place_item_finalisation = 1,
        notification_proposal = 0,
        notification_vote = 0,
    )
    
    yield (
        'Notification flags',
        user_settings.notification_flags,
        USER_SETTINGS_NOTIFICATION_FLAG_PAIRS,
        (
            '### Notification flags\n'
            '- adventure action: true\n'
            '- adventure recovery over: true\n'
            '- daily by waifu: true\n'
            '- daily reminder: false\n'
            '- gift: false\n'
            '- market-place item finalisation: true\n'
            '- proposal: false\n'
            '- vote: false'
        ),
    )
    

@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_flags_description(title, flags, option_bit_listing):
    output = [*produce_flags_description(title, flags, option_bit_listing)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
