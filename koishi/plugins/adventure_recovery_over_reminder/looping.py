__all__ = ('REMINDER_LOOPER',)

from ...bot_utils.time import unix_time_seconds_get

from ..reminder_notification_delivery_core import reminder_looper_create

from .notifier import notify_user
from .queries import get_entries_to_notify_with_connector, get_next_notification_unix_time_seconds


async def interval_getter(interval_default):
    """
    Gets when the next notification should be delivered at.
    
    This function is a coroutine.
    
    Parameters
    ----------
    interval_default : `int`
        Default interval to return.
    
    Returns
    -------
    interval : `int`
    """
    next_notification_date_time = await get_next_notification_unix_time_seconds()
    if next_notification_date_time is None:
        return interval_default
    
    return max(0, next_notification_date_time - unix_time_seconds_get())


REMINDER_LOOPER = reminder_looper_create(
    'adventure_recovery_over_reminder',
    get_entries_to_notify_with_connector,
    notify_user,
    interval_getter = interval_getter,
)
