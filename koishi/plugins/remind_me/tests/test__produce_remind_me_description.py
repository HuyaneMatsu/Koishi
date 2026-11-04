import vampytest

from ...unit_core import date_time_to_unix_time_seconds

from ..component_building import produce_remind_me_description
from ..remind_me import remind_me_create


def _iter_options():
    now = date_time_to_unix_time_seconds(2016, 5, 14, 0, 0, 0)
    user_id = 202610310040
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), None)
    
    yield (
        remind_me,
        now,
        (
            '### 2016-05-16 00:00:00 UTC; 2 days from now'
        ),
    )
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), None)
    remind_me.notification_scheduled_for = date_time_to_unix_time_seconds(2016, 5, 16, 0, 30, 0)
    
    yield (
        remind_me,
        now,
        (
            f'### 2016-05-16 00:00:00 UTC; 2 days from now\n'
            f'-# Delayed until <t:{remind_me.notification_scheduled_for}:T> due to delivery failure.'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_remind_me_description(remind_me, now):
    parts = [*produce_remind_me_description(remind_me, now)]
    for part in parts:
        vampytest.assert_instance(part, str)
    
    return ''.join(parts)
