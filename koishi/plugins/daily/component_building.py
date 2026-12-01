__all__ = ()

from hata import elapsed_time, create_text_display, create_row, create_button

from ...bot_utils.constants import EMOJI__HEART_CURRENCY, URL__KOISHI_TOP_GG

from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU
from ..user_settings_command import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER


def _produce_already_claimed_self_content(daily_can_claim_at):
    yield '**You already claimed your daily hearts for today\\~**\nCome back in '
    yield elapsed_time(daily_can_claim_at)
    yield '.'


def build_already_claimed_self_components(daily_can_claim_at):
    """
    Builds an already claimed component targeting yourself.
    
    Parameters
    ----------
    daily_can_claim_at : `DateTime`
        When the user can claim their daily.
    
    Returns
    -------
    components : ``list<Component>``
    """
    return [
        create_text_display(''.join([*_produce_already_claimed_self_content(daily_can_claim_at)]))
    ]


def _produce_already_claimed_other_content(daily_can_claim_at, target_user, guild_id):
    yield '**'
    yield target_user.name_at(guild_id)
    yield ' already claimed their daily hearts for today\\~**\nCome back in '
    yield elapsed_time(daily_can_claim_at)
    yield '.'


def build_already_claimed_other_components(daily_can_claim_at, target_user, guild_id):
    """
    Builds an already claimed components targeting someone else.
    
    Parameters
    ----------
    daily_can_claim_at : `DateTime`
        When the user can claim their daily.
    
    Returns
    -------
    components : ``list<Component>``
    """
    return [
        create_text_display(''.join([*_produce_already_claimed_other_content(
            daily_can_claim_at, target_user, guild_id
        )]))
    ]


def _produce_daily_claimed_self_content(received, balance_new, streak_old, streak_new, top_gg_notify):
    yield '**Here, some hearts for you\\~**\n**Come back tomorrow !**\nYou received '
    yield str(received)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' and now have '
    yield str(balance_new)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield '\n'
    
    
    if streak_new > streak_old:
        yield 'You are on a '
        yield str(streak_new)
        yield ' day streak! Keep up the good work!'
        
    elif streak_new < streak_old:
        yield 'You did not claim daily for more than 1 day, you lost '
        yield str(streak_old - streak_new)
        yield ' streak, and now you are at '
        yield str(streak_new)
        yield '.'
        
    else:
        yield 'You did not claim daily for 1 day, your daily stands at '
        yield str(streak_old)
        yield '.'
    
    if top_gg_notify:
        yield '\n\nPlease vote f' \
              'or me on [top.gg]('
        yield URL__KOISHI_TOP_GG
        yield ') for extra '
        yield EMOJI__HEART_CURRENCY.as_emoji
        yield ' <3'


def build_daily_claimed_self_components(received, balance_new, streak_old, streak_new, top_gg_notify):
    """
    Builds a daily-self claim components.
    
    Parameters
    ----------
    received : `int`
    balance_new : `int`
    streak_old : `int`
    streak_new : `int`
    top_gg_notify : `bool`
    
    Returns
    -------
    components : ``list<Component>``
    """
    return [
        create_text_display(''.join([*_produce_daily_claimed_self_content(
            received, balance_new, streak_old, streak_new, top_gg_notify
        )]))
    ]


def _produce_daily_claimed_other_content(received, balance_new, streak_old, streak_new, target_user, guild_id):
    yield '**How sweet, you claimed my hearts for your chosen one !**\n'
    
    yield target_user.name_at(guild_id)
    yield ' received '
    yield str(received)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' and now they have '
    yield str(balance_new)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield '\n'
    
    if streak_new > streak_old:
        yield 'They are on a '
        yield str(streak_new)
        yield ' day streak! Keep up the good work for them!'
        
    elif streak_new < streak_old:
        yield 'They did not claim daily for more than 1 day, they lost '
        yield str(streak_old - streak_new)
        yield ' streak, and now they have '
        yield str(streak_new)
        yield '.'
        
    else:
        yield 'They did not claim daily for 1 day, their daily stands at '
        yield str(streak_old)
        yield '.'


def build_daily_claimed_other_components(received, balance_new, streak_old, streak_new, target_user, guild_id):
    """
    Builds a daily-other claim components.
    
    Parameters
    ----------
    received : `int`
    balance_new : `int`
    streak_old : `int`
    streak_new : `int`
    target_user : ``ClientUserBase``
    guild_id : `int`
    
    Returns
    -------
    components : ``list<Component>``
    """
    return [
        create_text_display(''.join([*_produce_daily_claimed_other_content(
            received, balance_new, streak_old, streak_new, target_user, guild_id
        )]))
    ]


def _produce_daily_claimed_other_notification_content(received, balance_new, streak_new, source_user, guild_id):
    yield '**'
    yield source_user.name_at(guild_id)
    yield ' claimed daily hearts for you.**\nYou received '
    yield str(received)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield ' and now you have '
    yield str(balance_new)
    yield ' '
    yield EMOJI__HEART_CURRENCY.as_emoji
    yield '\nYou are on a '
    yield str(streak_new)
    yield ' day streak.'


def build_daily_claimed_other_notification_components(
    received, balance_new, streak_new, source_user, guild_id, add_disable_notifications_button
):
    """
    Builds daily claimed by other notification components.
    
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
    components : ``list<Component>``
    """
    components = []
    
    # Content
    
    components.append(create_text_display(''.join([*_produce_daily_claimed_other_notification_content(
        received, balance_new, streak_new, source_user, guild_id
    )])))
    
    # Control
    
    if add_disable_notifications_button:
        components.append(create_row(
            create_button(
                'I don\'t want notifs, nya!!',
                custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER(
                    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU,
                    0,
                ),
            )))
    
    return components
