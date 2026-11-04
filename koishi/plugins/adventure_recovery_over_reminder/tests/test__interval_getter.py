import vampytest

from ....bot_utils.time import unix_time_seconds_get

from ..looping import interval_getter


async def test__interval_getter__default():
    """
    Tests whether ``interval_getter`` works as intended.
    
    This function is a coroutine.
    
    Case: default.
    """
    interval_default = 60
    
    async def get_next_notification_unix_time_seconds():
        return None
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_unix_time_seconds = get_next_notification_unix_time_seconds,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_eq(output, interval_default)


async def test__interval_getter__custom_positive():
    """
    Tests whether ``interval_getter`` works as intended.
    
    This function is a coroutine.
    
    Case: custom, positive.
    """
    interval_default = 60
    now = unix_time_seconds_get()
    interval_custom = 90
    
    async def get_next_notification_unix_time_seconds():
        nonlocal interval_custom
        nonlocal now
        return now + interval_custom
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_unix_time_seconds = get_next_notification_unix_time_seconds,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_true(output > interval_custom - 1 and output < interval_custom + 1)


async def test__interval_getter__custom_negative():
    """
    Tests whether ``interval_getter`` works as intended.
    
    This function is a coroutine.
    
    Case: custom, positive.
    """
    interval_default = 60
    now = unix_time_seconds_get()
    interval_custom = 90
    
    async def get_next_notification_unix_time_seconds():
        nonlocal interval_custom
        nonlocal now
        return now - interval_custom
    
    mocked = vampytest.mock_globals(
        interval_getter,
        get_next_notification_unix_time_seconds = get_next_notification_unix_time_seconds,
    )
    
    output = await mocked(interval_default)
    
    vampytest.assert_instance(output, int)
    vampytest.assert_eq(output, 0)
