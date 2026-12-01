import vampytest
from hata import Component, User, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ..component_building import build_daily_claimed_other_components


def _iter_options():
    yield (
        123,
        1566,
        20,
        21,
        User.precreate(202412110001, name = 'Remilia'),
        0,
        [
            create_text_display(
                f'**How sweet, you claimed my hearts for your chosen one !**\n'
                f'Remilia received 123 {EMOJI__HEART_CURRENCY} and now they have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'They are on a 21 day streak! Keep up the good work for them!'
            ),
        ],
    )
    
    yield (
        123,
        1566,
        20,
        20,
        User.precreate(202412110002, name = 'Remilia'),
        0,
        [
            create_text_display(
                f'**How sweet, you claimed my hearts for your chosen one !**\n'
                f'Remilia received 123 {EMOJI__HEART_CURRENCY} and now they have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'They did not claim daily for 1 day, their daily stands at 20.'
            ),
        ],
    )
    
    yield (
        123,
        1566,
        20,
        18,
        User.precreate(202412110003, name = 'Remilia'),
        0,
        [
            create_text_display(
                f'**How sweet, you claimed my hearts for your chosen one !**\n'
                f'Remilia received 123 {EMOJI__HEART_CURRENCY} and now they have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'They did not claim daily for more than 1 day, they lost 2 streak, and now they have 18.'
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_daily_claimed_other_components(received, balance_new, streak_old, streak_new, target_user, guild_id):
    output = build_daily_claimed_other_components(received, balance_new, streak_old, streak_new, target_user, guild_id)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
