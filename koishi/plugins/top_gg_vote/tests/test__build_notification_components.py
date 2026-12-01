import vampytest
from hata import Component, create_button, create_row, create_text_display

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ..component_building import build_notification_components


def _iter_options():
    yield (
        1000,
        2000,
        20,
        1,
        [
            create_text_display(
                f'**You voted for me, Its so embarrassing. *blushes***\n'
                f'You received 1000 {EMOJI__HEART_CURRENCY} and now you have 2000 {EMOJI__HEART_CURRENCY} .\n'
                f'You are on a 20 day streak.'
            ),
            create_row(
                create_button(
                    'I don\'t want notifs, nya!!',
                    custom_id = 'user_settings.notification_flags.change.6.0',
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_notification_components(received, balance_new, streak_new, add_disable_notifications_button):
    output = build_notification_components(received, balance_new, streak_new, add_disable_notifications_button)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
