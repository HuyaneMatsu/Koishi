import vampytest

from ....bot_utils.time import unix_time_seconds_get

from ..constants import NOTIFICATION_AT_DEFAULT
from ..looping import interval_getter


async def test__interval_getter__default():
    interval_default = 60
    
    async def get_next_notification_scheduled_for():
        return NOTIFICATION_AT_DEFAULT
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_scheduled_for = get_next_notification_scheduled_for,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_eq(output, interval_default)


async def test__interval_getter__custom_positive():
    interval_default = 60
    now = unix_time_seconds_get()
    interval_custom = 90
    
    async def get_next_notification_scheduled_for():
        nonlocal interval_custom
        nonlocal now
        return now + interval_custom
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_scheduled_for = get_next_notification_scheduled_for,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_true(output > interval_custom - 1 and output < interval_custom + 1)


async def test__interval_getter__custom_negative():
    interval_default = 60
    now = unix_time_seconds_get()
    interval_custom = 90
    
    async def get_next_notification_scheduled_for():
        nonlocal interval_custom
        nonlocal now
        return now - interval_custom
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_scheduled_for = get_next_notification_scheduled_for,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_eq(output, 0)
