import vampytest

from ..remind_me import RemindMe, remind_me_create, remind_me_create_from_entry


def assert_remind_me_fields_set(remind_me):
    vampytest.assert_instance(remind_me, RemindMe)
    vampytest.assert_instance(remind_me.entry_id, int)
    vampytest.assert_instance(remind_me.note, str, nullable = True)
    vampytest.assert_instance(remind_me.notification_scheduled_for, int)
    vampytest.assert_instance(remind_me.notify_at, int)
    vampytest.assert_instance(remind_me.user_id, int)


def test__remind_me_create():
    note = 'hey mister'
    notify_at = 1000000
    user_id = 202610310001
    
    remind_me = remind_me_create(user_id, notify_at, note)
    assert_remind_me_fields_set(remind_me)
    
    vampytest.assert_eq(remind_me.entry_id, 0)
    vampytest.assert_eq(remind_me.note, note)
    vampytest.assert_eq(remind_me.notification_scheduled_for, notify_at)
    vampytest.assert_eq(remind_me.notify_at, notify_at)
    vampytest.assert_eq(remind_me.user_id, user_id)


def test__remind_me_create_from_entry():
    entry_id = 6
    note = 'hey mister'
    notify_at = 1000000
    notification_scheduled_for = 1000001
    user_id = 202610310000
    
    entry = {
        'id': entry_id,
        'note': note,
        'notification_scheduled_for': notification_scheduled_for,
        'notify_at': notify_at,
        'user_id': user_id,
    }
    
    remind_me = remind_me_create_from_entry(entry)
    assert_remind_me_fields_set(remind_me)
    
    vampytest.assert_eq(remind_me.entry_id, entry_id)
    vampytest.assert_eq(remind_me.note, note)
    vampytest.assert_eq(remind_me.notification_scheduled_for, notification_scheduled_for)
    vampytest.assert_eq(remind_me.notify_at, notify_at)
    vampytest.assert_eq(remind_me.user_id, user_id)
