import vampytest
from hata import Component, GuildProfile, User, create_button, create_container, create_row, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ...balance_rendering.constants import COLOR_CODE_GREEN, COLOR_CODE_RESET

from ..component_building import build_notification_components


def _iter_options():
    user_id = 202502220052
    guild_id = 202502220053
    user = User.precreate(user_id, name = 'Koishi')
    user.guild_profiles[guild_id] = GuildProfile(nick = 'Flower')
    
    yield (
        2000,
        1000,
        user,
        0,
        None,
        0,
        [
            create_text_display(
                f'**Aww, love is in the air**\n'
                f'You have been gifted 1000 {EMOJI__HEART_CURRENCY} by Koishi.\n'
                f'\n'
                f'**Your {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'2000 {COLOR_CODE_GREEN}->{COLOR_CODE_RESET} 3000\n'
                f'```'
            ),
        ],
    )
    
    yield (
        2000,
        1000,
        user,
        guild_id,
        'mrrr',
        1,
        [
            create_text_display(
                f'**Aww, love is in the air**\n'
                f'You have been gifted 1000 {EMOJI__HEART_CURRENCY} by Flower.\n'
                f'\n'
                f'**Your {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'2000 {COLOR_CODE_GREEN}->{COLOR_CODE_RESET} 3000\n'
                f'```\n'
                f'\n'
                f'Message:'
            ),
            create_container(
                create_text_display(
                    'mrrr',
                ),
            ),
            create_row(
                create_button(
                    'I don\'t want notifs, nya!!',
                    custom_id = 'user_settings.notification_flags.change.3.0',
                )
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_notification_components(
    target_balance, amount, source_user, guild_id, message, add_disable_notifications_button
):
    output = build_notification_components(
        target_balance, amount, source_user, guild_id, message, add_disable_notifications_button
    )
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
