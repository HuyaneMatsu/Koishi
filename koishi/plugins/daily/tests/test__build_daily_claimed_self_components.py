import vampytest
from hata import Component, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY, URL__KOISHI_TOP_GG

from ..component_building import build_daily_claimed_self_components


def _iter_options():
    yield (
        123,
        1566,
        20,
        21,
        True,
        [
            create_text_display(
                f'**Here, some hearts for you\\~**\n**Come back tomorrow !**\n'
                f'You received 123 {EMOJI__HEART_CURRENCY} and now have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'You are on a 21 day streak! Keep up the good work!\n'
                f'\n'
                f'Please vote for me on [top.gg]({URL__KOISHI_TOP_GG}) for extra {EMOJI__HEART_CURRENCY} <3'
            ),
        ],
    )
    
    yield (
        123,
        1566,
        20,
        20,
        False,
        [
            create_text_display(
                f'**Here, some hearts for you\\~**\n**Come back tomorrow !**\n'
                f'You received 123 {EMOJI__HEART_CURRENCY} and now have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'You did not claim daily for 1 day, your daily stands at 20.'
            ),
        ],
    )
    
    yield (
        123,
        1566,
        20,
        18,
        False,
        [
            create_text_display(
                f'**Here, some hearts for you\\~**\n**Come back tomorrow !**\n'
                f'You received 123 {EMOJI__HEART_CURRENCY} and now have 1566 {EMOJI__HEART_CURRENCY}\n'
                f'You did not claim daily for more than 1 day, you lost 2 streak, and now you are at 18.'
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_daily_claimed_self_components(received, balance_new, streak_old, streak_new, top_gg_notify):
    output = build_daily_claimed_self_components(received, balance_new, streak_old, streak_new, top_gg_notify)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
