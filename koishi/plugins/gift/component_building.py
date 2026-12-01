__all__ = ()

from hata import create_button, create_container, create_row, create_text_display

from ...bot_utils.constants import EMOJI__HEART_CURRENCY

from ..balance_rendering import produce_modification_description
from ..user_settings_command import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER
from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT


def _produce_success_content(source_balance, target_balance, amount, target_user, guild_id, message):
    yield '**Aww, so lovely**\nYou gifted '
    yield str(amount)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' to '
    yield target_user.name_at(guild_id)
    yield '.\n\n**Your '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ':**\n'
    yield from produce_modification_description(source_balance, -amount)
    yield '\n\n**Their '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ':**\n'
    yield from produce_modification_description(target_balance, amount)
    if (message is not None):
        yield '\n\n'
        yield 'Message:'


def build_success_components(source_balance, target_balance, amount, target_user, guild_id, message):
    """
    Builds a success components when the hearts are being gifted.
    
    Parameters
    ----------
    source_balance : `int`
    target_balance : `int`
    amount : `int`
    target_user : ``ClientUserBase``
    guild_id : `int`
    message : `None | str`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Content
    
    components.append(create_text_display(
        ''.join([*_produce_success_content(source_balance, target_balance, amount, target_user, guild_id, message)])
    ))
    
    # Message
    
    if (message is not None):
        components.append(create_container(create_text_display(message)))
    
    return components


def _produce_notification_content(target_balance, amount, source_user, guild_id, message):
    yield '**Aww, love is in the air**\nYou have been gifted '
    yield str(amount)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' by '
    yield source_user.name_at(guild_id)
    yield '.\n\n**Your '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ':**\n'
    yield from produce_modification_description(target_balance, amount)
    if (message is not None):
        yield '\n\n'
        yield 'Message:'


def build_notification_components(
    target_balance, amount, source_user, guild_id, message, add_disable_notifications_button
):
    """
    Builds a notification components when hearts were gifted.
    
    Parameters
    ----------
    target_balance : `int`
    amount : `int`
    source_user : ``ClientUserBase``
    guild_id : `int`
    message : `None | str`
    add_disable_notifications_button : `int`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Content
    
    components.append(create_text_display(
        ''.join([*_produce_notification_content(target_balance, amount, source_user, guild_id, message)])
    ))
    
    # Message
    
    if (message is not None):
        components.append(create_container(create_text_display(message)))
    
    # Control
    
    if add_disable_notifications_button:
        components.append(create_row(
            create_button(
                'I don\'t want notifs, nya!!',
                custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER(
                    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT,
                    0,
                ),
            ),
        ))
    
    return components
