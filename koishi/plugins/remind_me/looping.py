__all__ = ('REMINDER_LOOPER',)

from ...bot_utils.time import unix_time_seconds_get

from ..reminder_notification_delivery_core import reminder_looper_create

from .constants import NOTIFICATION_AT_DEFAULT
from .notifier import notify_user
from .queries import get_entries_to_notify_with_connector, get_next_notification_scheduled_for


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
    next_notification_date_time = await get_next_notification_scheduled_for()
    if next_notification_date_time == NOTIFICATION_AT_DEFAULT:
        return interval_default
    
    return max(next_notification_date_time - unix_time_seconds_get(), 0)


REMINDER_LOOPER = reminder_looper_create(
    'adventure_recovery_over_reminder',
    get_entries_to_notify_with_connector,
    notify_user,
    interval_getter = interval_getter,
)
