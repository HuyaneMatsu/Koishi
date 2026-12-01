import vampytest
from hata import Component, User, create_button, create_row, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ..component_building import build_daily_claimed_other_notification_components


def _iter_options():
    yield (
        123,
        1566,
        21,
        User.precreate(202412110004, name = 'Remilia'),
        0,
        1,
        [
            create_text_display(
                f'**Remilia claimed daily hearts for you.**\n'
                f'You received 123 {EMOJI__HEART_CURRENCY} and now you have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'You are on a 21 day streak.'
            ),
            create_row(create_button(
                'I don\'t want notifs, nya!!',
                custom_id = 'user_settings.notification_flags.change.1.0',
            )),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_daily_claimed_other_notification_components(
    received, balance_new, streak_new, source_user, guild_id, add_disable_notifications_button
):
    """
    Tests whether ``build_daily_claimed_other_notification_components`` works as intended.
    
    Parameters
    ----------
    received : `int`
    balance_new : `int`
    streak_new : `int`
    source_user : ``ClientUserBase``
    guild_id : `int`
    add_disable_notifications_button : `int`
    
    Returns
    -------
    output : ``list<Component>``
    """
    output = build_daily_claimed_other_notification_components(
        received, balance_new, streak_new, source_user, guild_id, add_disable_notifications_button
    )
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
