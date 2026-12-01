__all__ = ()

from hata import create_button, create_row, create_text_display

from ..user_settings_command import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER
from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE

from ...bot_utils.constants import EMOJI__HEART_CURRENCY


def _produce_notification_content(received, balance_new, streak_new):
    yield '**You voted for me, Its so embarrassing. *blushes***\nYou received '
    yield str(received)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' and now you have '
    yield str(balance_new)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' .\nYou are on a '
    yield str(streak_new)
    yield ' day streak.'


def build_notification_components(received, balance_new, streak_new, add_disable_notifications_button):
    """
    Builds notification components.
    
    Parameters
    ----------
    received : `int`
    balance_new : `int`
    streak_new : `int`
    add_disable_notifications_button : `bool`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Content
    
    components.append(create_text_display(
        ''.join([*_produce_notification_content(received, balance_new, streak_new)])
    ))
    
    # Control
    
    if add_disable_notifications_button:
        components.append(create_row(
            create_button(
                'I don\'t want notifs, nya!!',
                custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER(
                    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE,
                    0,
                ),
            ),
        ))
    
    return components
