import vampytest
from hata import Component, GuildProfile, User, create_container, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ...balance_rendering.constants import COLOR_CODE_GREEN, COLOR_CODE_RED, COLOR_CODE_RESET

from ..component_building import build_success_components


def _iter_options():
    user_id = 202502220050
    guild_id = 202502220051
    user = User.precreate(user_id, name = 'Koishi')
    user.guild_profiles[guild_id] = GuildProfile(nick = 'Flower')
    
    yield (
        6000,
        2000,
        1000,
        user,
        0,
        None,
        [
            create_text_display(
                f'**Aww, so lovely**\n'
                f'You gifted 1000 {EMOJI__HEART_CURRENCY} to Koishi.\n'
                f'\n'
                f'**Your {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'6000 {COLOR_CODE_RED}->{COLOR_CODE_RESET} 5000\n'
                f'```\n'
                f'\n'
                f'**Their {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'2000 {COLOR_CODE_GREEN}->{COLOR_CODE_RESET} 3000\n'
                f'```'
            ),
        ],
    )
    
    yield (
        6000,
        2000,
        1000,
        user,
        guild_id,
        'mrrr',
        [
            create_text_display(
                f'**Aww, so lovely**\n'
                f'You gifted 1000 {EMOJI__HEART_CURRENCY} to Flower.\n'
                f'\n'
                f'**Your {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'6000 {COLOR_CODE_RED}->{COLOR_CODE_RESET} 5000\n'
                f'```\n'
                f'\n'
                f'**Their {EMOJI__HEART_CURRENCY}:**\n'
                f'```ansi\n'
                f'2000 {COLOR_CODE_GREEN}->{COLOR_CODE_RESET} 3000\n'
                f'```\n'
                f'\n'
                f'Message:'
            ),
            create_container(
                create_text_display('mrrr')
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_success_components(source_balance, target_balance, amount, target_user, guild_id, message):
    output = build_success_components(source_balance, target_balance, amount, target_user, guild_id, message)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
