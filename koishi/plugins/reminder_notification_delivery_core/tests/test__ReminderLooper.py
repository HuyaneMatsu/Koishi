from types import FunctionType

import vampytest
from scarletio import TimerHandle, skip_ready_cycle

from ....bot_utils.time import unix_time_seconds_get

from ..looper import (
    ReminderLooper, reminder_looper_create, reminder_looper_ensure_step_at_unix_time_seconds,
    reminder_looper_start, reminder_looper_step, reminder_looper_stop
)


def assert_reminder_looper_fields_set(reminder_looper):
    vampytest.assert_instance(reminder_looper, ReminderLooper)
    vampytest.assert_instance(reminder_looper.entries_getter, FunctionType)
    vampytest.assert_instance(reminder_looper.handle, TimerHandle, nullable = True)
    vampytest.assert_instance(reminder_looper.interval_default, float)
    vampytest.assert_instance(reminder_looper.interval_getter, FunctionType, nullable = True)
    vampytest.assert_instance(reminder_looper.location, str)
    vampytest.assert_instance(reminder_looper.notifier, FunctionType)
    vampytest.assert_instance(reminder_looper.running, bool)


def test__reminder_looper_create():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    async def interval_getter(input_interval_default):
        return input_interval_default
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
        interval_getter = interval_getter,
    )
    assert_reminder_looper_fields_set(reminder_looper)
    
    vampytest.assert_is(reminder_looper.entries_getter, entries_getter)
    vampytest.assert_is(reminder_looper.handle, None)
    vampytest.assert_eq(reminder_looper.interval_default, interval_default)
    vampytest.assert_eq(reminder_looper.location, location)
    vampytest.assert_is(reminder_looper.notifier, notifier)
    vampytest.assert_eq(reminder_looper.running, False)


async def test__reminder_looper_start__not_yet_started():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    
    step_remind_loop_called = False
    
    async def reminder_looper_step__patched(input_reminder_looper):
        nonlocal step_remind_loop_called
        step_remind_loop_called = True
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    
    mocked = vampytest.mock_globals(
        reminder_looper_start,
        3,
        reminder_looper_step = reminder_looper_step__patched,
    )
    
    mocked(reminder_looper)
    
    try:
        await skip_ready_cycle()
        
        vampytest.assert_true(step_remind_loop_called)
        vampytest.assert_eq(reminder_looper.running, True)
    
    finally:
        reminder_looper_stop(reminder_looper)


async def test__reminder_looper_start_already_started():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    
    step_remind_loop_called = False
    
    async def reminder_looper_step__patched(input_reminder_looper):
        nonlocal step_remind_loop_called
        step_remind_loop_called = True
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper.running = True
    reminder_looper.handle = TimerHandle(0.0, lambda : None, ())
    
    
    mocked = vampytest.mock_globals(
        reminder_looper_start,
        3,
        reminder_looper_step = reminder_looper_step__patched,
    )
    
    mocked(reminder_looper)
    
    try:
        await skip_ready_cycle()
        
        vampytest.assert_false(step_remind_loop_called)
    
    finally:
        reminder_looper_stop(reminder_looper)


async def test__reminder_looper_step():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    execute_remind_called = False
    
    async def execute_remind(input_location, input_entries_getter, input_notifier):
        nonlocal location
        nonlocal entries_getter
        nonlocal notifier
        nonlocal execute_remind_called
        vampytest.assert_eq(input_location, location)
        vampytest.assert_eq(input_entries_getter, entries_getter)
        vampytest.assert_eq(input_notifier, notifier)
        execute_remind_called = True
        
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper.running = True
    reminder_looper.handle = TimerHandle(0.0, lambda : None, ())
    
    mocked = vampytest.mock_globals(
        reminder_looper_step,
        execute_remind = execute_remind,
    )
    
    try:
        await mocked(reminder_looper)
    
    finally:
        handle = reminder_looper.handle
        if (handle is not None):
            handle.cancel()
            handle = None
    
    await skip_ready_cycle()
    vampytest.assert_true(execute_remind_called)


def test__reminder_looper_stop__not_yet_ended():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper.running = True
    reminder_looper.handle = handle = TimerHandle(0.0, lambda : None, ())
    
    try:
        reminder_looper_stop(reminder_looper)
        
        vampytest.assert_eq(reminder_looper.running, False)
        vampytest.assert_true(handle.cancelled)
    
    finally:
        handle.cancel()
        handle = None


def test__reminder_looper_stop__already_stopped():
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    
    reminder_looper_stop(reminder_looper)
    vampytest.assert_eq(reminder_looper.running, False)
    vampytest.assert_is(reminder_looper.handle, None)


def test__reminder_looper_ensure_step_at_unix_time_seconds__not_started():
    now = unix_time_seconds_get()
    
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    
    reminder_looper_ensure_step_at_unix_time_seconds(reminder_looper, now + 60)
    vampytest.assert_is(reminder_looper.handle, None)


def test__reminder_looper_ensure_step_at_unix_time_seconds__not_started__started_in_step():
    now = unix_time_seconds_get()
    
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 0.0001
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper.running = True
    
    handle = None
    try:
        reminder_looper_ensure_step_at_unix_time_seconds(reminder_looper, now + 60)
        handle = reminder_looper.handle
        vampytest.assert_is_not(handle, None)
        vampytest.assert_instance(handle, TimerHandle)
    
    finally:
        if (handle is not None):
            handle.cancel()
            handle = None
        
        reminder_looper.running = False


async def test__reminder_looper_ensure_step_at_unix_time_seconds__started_further():
    now = unix_time_seconds_get()
    
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 60.0
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper_start(reminder_looper)
        
    try:
        await skip_ready_cycle()
        
        handle = reminder_looper.handle
        vampytest.assert_is_not(handle, None)
        vampytest.assert_instance(handle, TimerHandle)
        handle.cancel()
        
        old_handle = reminder_looper.handle
        vampytest.assert_is_not(handle, None)
        vampytest.assert_instance(handle, TimerHandle)
        
        
        reminder_looper_ensure_step_at_unix_time_seconds(reminder_looper, now + 30)
        
        new_handle = reminder_looper.handle
        vampytest.assert_is_not(new_handle, None)
        vampytest.assert_instance(new_handle, TimerHandle)
        
        vampytest.assert_is_not(old_handle, new_handle)
        vampytest.assert_true(old_handle.cancelled)
    
    finally:
        reminder_looper_stop(reminder_looper)


async def test__reminder_looper_ensure_step_at_unix_time_seconds__started_closer():
    now = unix_time_seconds_get()
    
    location = 'hell'
    
    async def entries_getter(input_connector):
        return []
    
    async def notifier(entry):
        return True
    
    interval_default = 60
    
    reminder_looper = reminder_looper_create(
        location,
        entries_getter,
        notifier,
        interval_default = interval_default,
    )
    reminder_looper_start(reminder_looper)
    
    try:
        await skip_ready_cycle()
        
        old_handle = reminder_looper.handle
        vampytest.assert_is_not(old_handle, None)
        vampytest.assert_instance(old_handle, TimerHandle)
        
        
        reminder_looper_ensure_step_at_unix_time_seconds(reminder_looper, now + 90)
        
        new_handle = reminder_looper.handle
        vampytest.assert_is_not(new_handle, None)
        vampytest.assert_instance(new_handle, TimerHandle)
        
        vampytest.assert_is(old_handle, new_handle)
        vampytest.assert_false(old_handle.cancelled)
    
    finally:
        reminder_looper_stop(reminder_looper)
