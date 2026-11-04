__all__ = ('RemindMe', 'remind_me_create', 'remind_me_create_from_entry')

from scarletio import RichType


class RemindMe(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Remind me entry.
    
    Attributes
    ----------
    entry_id : `int`
        The entry's identifier.
    
    note : `None | str`
        Note to notify with.
    
    notification_scheduled_for : `int`
        When the notification is scheduled to be delivered at.
    
    notify_at : `int`
        When the notification should be delivered at.
    
    user_id : `int`
        The owner user's identifier.
    """
    __slots__ = ('entry_id', 'note', 'notification_scheduled_for', 'notify_at', 'user_id')


def remind_me_create(user_id, notify_at, note):
    """
    Creates a new remind me.
    
    Parameters
    ----------
    user_id : `int`
        The owner user's identifier.
    
    notify_at : `int`
        When the notification should be delivered at.
    
    note : `None | str`
        Note to notify with.
    """
    remind_me = object.__new__(RemindMe)
    remind_me.entry_id = 0
    remind_me.note = note
    remind_me.notification_scheduled_for = notify_at
    remind_me.notify_at = notify_at
    remind_me.user_id = user_id
    return remind_me


def remind_me_create_from_entry(entry):
    """
    Creates a remind me from the given entry.
    
    Parameters
    ----------
    entry : `sqlalchemy.engine.result.RowProxy`
        The entry to create the instance based on.
    
    Returns
    -------
    remind_me : ``RemindMe``
    """
    remind_me = object.__new__(RemindMe)
    remind_me.entry_id = entry['id']
    remind_me.note = entry['note']
    remind_me.notification_scheduled_for = entry['notification_scheduled_for']
    remind_me.notify_at = entry['notify_at']
    remind_me.user_id = entry['user_id']
    return remind_me
