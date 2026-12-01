__all__ = ()

from datetime import datetime as DateTime, timedelta as TimeDelta, timezone as TimeZone

from ...bot_utils.daily import calculate_daily_new, calculate_vote_for
from ...bot_utils.user_getter import get_user
from ...bot_utils.utils import send_embed_to
from ...bots import MAIN_CLIENT

from ..user_balance import (
    user_balance_get, user_balance_save, user_balance_modify_balance_by, user_balance_set_streak,
    user_balance_set_daily_can_claim_at, user_balance_set_top_gg_voted_at, user_balance_increment_count_top_gg_vote
)
from ..user_settings_core import (
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE, preferred_client_get_for_user, user_settings_get,
    user_settings_modify_notification_acknowledgement_flags, user_settings_save
)

from .component_building import build_notification_components


DELTA_BETWEEN_VOTES_MIN = TimeDelta(minutes = 1)


async def handle_top_gg_vote(external_event):
    """
    Handles a top.gg vote.
    
    This function is a coroutine.
    
    Parameters
    ----------
    external_event : ``ExternalEvent``
        The received event about the vote.
    """
    user = await get_user(external_event.user_id)
    
    user_balance = await user_balance_get(external_event.user_id)
    now = DateTime.now(TimeZone.utc)
    
    if now - user_balance.top_gg_voted_at < DELTA_BETWEEN_VOTES_MIN:
        return
    
    streak_new, daily_can_claim_at = calculate_daily_new(user_balance.streak, user_balance.daily_can_claim_at, now)
    received = calculate_vote_for(user, streak_new)
    streak_new += 1
    balance_new = user_balance.balance + received
    
    user_balance_modify_balance_by(user_balance, received)
    user_balance_set_streak(user_balance, streak_new)
    user_balance_set_daily_can_claim_at(user_balance, max(daily_can_claim_at, now))
    user_balance_increment_count_top_gg_vote(user_balance)
    user_balance_set_top_gg_voted_at(user_balance, now)
    await user_balance_save(user_balance)
    

    target_user_settings = await user_settings_get(external_event.user_id)
    if (target_user_settings.notification_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE) & 1:
        add_disable_notifications_button = (
            not ((target_user_settings.notification_acknowledgement_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE) & 1)
        )
        await send_embed_to(
            preferred_client_get_for_user(user, target_user_settings.preferred_client_id, MAIN_CLIENT),
            user.id,
            None,
            build_notification_components(received, balance_new, streak_new, add_disable_notifications_button),
        )
        if add_disable_notifications_button:
            user_settings_modify_notification_acknowledgement_flags(
                target_user_settings,
                (
                    target_user_settings.notification_acknowledgement_flags |
                    (1 << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE)
                )
            )
            await user_settings_save(target_user_settings)
