__all__ = ('REMINDER_LOOPER',)


from ..reminder_notification_delivery_core import reminder_looper_create

from .notifier import notify_user
from .queries import get_entries_to_notify_with_connector


REMINDER_LOOPER = reminder_looper_create(
    'daily_reminder',
    get_entries_to_notify_with_connector,
    notify_user,
)
