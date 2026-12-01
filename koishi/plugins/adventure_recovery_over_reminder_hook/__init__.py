__all__ = ('set_closest_adventure_recovery_over_reminder',)

from datetime import datetime as DateTime, timezone as TimeZone
from math import ceil

from scarletio import Task, copy_docs, get_event_loop

from config import MARISA_MODE


try:
    from ..adventure_recovery_over_reminder import REMINDER_LOOPER as ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER
    from ..reminder_notification_delivery_core import reminder_looper_ensure_step_at_unix_time_seconds
except ImportError:
    if not MARISA_MODE:
        raise
    
    ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER = None
    reminder_looper_ensure_step_at_unix_time_seconds = lambda reminder_loop, date_time: None


try:
    from ..user_settings_core import (
        USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER,
        user_settings_notification_flags_adventure_recovery_over_hook_set, user_settings_get
    )
except ImportError:
    if not MARISA_MODE:
        raise
    
    user_settings_notification_flags_adventure_recovery_over_hook_set = None
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER = 0
    user_settings_get = None


try:
    from ..user_stats_core import user_stats_get, user_stats_save, user_stats_set_recovering_until_notification_at
except ImportError:
    if not MARISA_MODE:
        raise
    
    user_stats_get = None
    user_stats_save = None
    def user_stats_set_recovering_until_notification_at(user_stats, date_time):
        return


LOOP = get_event_loop()    


async def set_closest_adventure_recovery_over_reminder(user_stats, date_time):
    """
    Sets the closest adventure recovery over reminder's date time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_stats : ``UserStats``
        The user's stats.
    
    date_time : `DateTime`
        Date time to set.
    """
    user_settings = await user_settings_get(user_stats.user_id)
    if (user_settings.notification_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER) & 1:
        reminder_looper_ensure_step_at_unix_time_seconds(
            ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER, ceil(date_time.timestamp())
        )
        user_stats_set_recovering_until_notification_at(user_stats, date_time)


if (user_settings_get is None) or (ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER is None):
    @copy_docs(set_closest_adventure_recovery_over_reminder)
    async def set_closest_adventure_recovery_over_reminder(user_stats, date_time):
        return None


async def _adventure_recover_over_reminder_option_hook(user_id):
    """
    Sets the closest adventure recovery over reminder's date time; ensured by the reminder hook.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The user's identifier who enabled the hook.
    """
    user_stats = await user_stats_get(user_id)
    recovering_until = user_stats.recovering_until
    if (recovering_until is not None) and (recovering_until > DateTime.now(TimeZone.utc)):
        user_stats_set_recovering_until_notification_at(user_stats, recovering_until)
        await user_stats_save(user_stats)
        reminder_looper_ensure_step_at_unix_time_seconds(
            ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER, ceil(recovering_until.timestamp())
        )


def adventure_recover_over_reminder_option_hook(user_settings, value):
    """
    Hook added to adventure recovery notification option. Called when the notification changes.
    
    Parameters
    ---------
    user_settings : ``UserSettings`
        The changed user settings.
    
    value : `int`
        The new value of the option.
    """
    if value:
        Task(LOOP, _adventure_recover_over_reminder_option_hook(user_settings.user_id))


if (user_stats_get is None) or (user_stats_save is None) or (ADVENTURE_RECOVERY_OVER_REMINDER_LOOPER is None):
    @copy_docs(_adventure_recover_over_reminder_option_hook)
    async def _adventure_recover_over_reminder_option_hook(user_id):
        return
    
    @copy_docs(adventure_recover_over_reminder_option_hook)
    def adventure_recover_over_reminder_option_hook(user_settings, value):
        return


if (user_settings_notification_flags_adventure_recovery_over_hook_set is not None):
    user_settings_notification_flags_adventure_recovery_over_hook_set(adventure_recover_over_reminder_option_hook)
