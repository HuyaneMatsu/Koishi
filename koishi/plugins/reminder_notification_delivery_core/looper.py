__all__ = (
    'ReminderLooper', 'reminder_looper_create', 'reminder_looper_ensure_step_at_unix_time_seconds',
    'reminder_looper_start', 'reminder_looper_step', 'reminder_looper_stop'
)

from time import monotonic

from hata import KOKORO
from scarletio import RichType, Task

from config import MARISA_MODE

from ...bot_utils.time import unix_time_seconds_get

from .reminding import execute_remind, request_interval


REMIND_INTERVAL = 30 * 60 # half hour
if MARISA_MODE:
    REMIND_INTERVAL //= 60


class ReminderLooper(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Base type to loop a reminder.
    
    Attributes
    ----------
    entries_getter : `CoroutineFunctionType`
        A function to get the entries to be reminded.
    
    handle : ``None | TimerHandle``
        Ensured handle on the event loop.
    
    interval_getter : `None | CoroutineFunctionType`
        Function to get the amount of time till next call.
    
    interval_default : `int`
        The amount of seconds between runs.
    
    location : `str`
        Location name to use for exception handler.
    
    notifier : `CoroutineFunctionType`
        Notifier function.
    
    running : `bool`
        Whether the looper is currently running.
    """
    __slots__ = ('entries_getter', 'handle', 'interval_default', 'interval_getter', 'location', 'notifier', 'running')


def reminder_looper_create(
    location, entries_getter, notifier, *, interval_default = REMIND_INTERVAL, interval_getter = None
):
    """
    Creates a new reminder looper.
    
    Parameters
    ----------
    location : `str`
        Location name to use for exception handler.
    
    entries_getter : `CoroutineFunctionType`
        A function to get the entries to be reminded.
    
    notifier : ``CoroutineFunctionType`
        Notifier function.
    
    interval_default : `int` = `REMIND_INTERVAL`, Optional (Keyword only)
        The amount of seconds between runs.
    
    interval_getter : `None | CoroutineFunctionType`, Optional (Keyword only)
        Function to get the amount of time till next call.
    
    Returns
    -------
    reminder_looper : ``ReminderLooper``
    """
    reminder_looper = object.__new__(ReminderLooper)
    reminder_looper.entries_getter = entries_getter
    reminder_looper.handle = None
    reminder_looper.interval_default = interval_default
    reminder_looper.interval_getter = interval_getter
    reminder_looper.location = location
    reminder_looper.notifier = notifier
    reminder_looper.running = False
    return reminder_looper


def reminder_looper_stop(reminder_looper):
    """
    Ends the remind loop.
    
    Parameters
    ----------
    reminder_looper : ``ReminderLooper``
    """
    reminder_looper.running = False
    
    handle = reminder_looper.handle
    if (handle is not None):
        reminder_looper.handle = None
        handle.cancel()


def reminder_looper_start(reminder_looper):
    """
    Begins the remind loop.
    """
    if reminder_looper.running:
        return
    
    reminder_looper.running = True
    
    if (reminder_looper.handle is None):
        Task(KOKORO, reminder_looper_step(reminder_looper))


def reminder_looper_ensure_step_at_unix_time_seconds(reminder_looper, unix_time_seconds):
    """
    Ff the given date time is earlier than the current step, ensures that the step's occurrence is set to it.
    
    Parameters
    ----------
    reminder_looper : ``ReminderLooper``
    unix_time_seconds : `int`
    """
    if not reminder_looper.running:
        return
    
    expected_occurrence = monotonic() + unix_time_seconds - unix_time_seconds_get()
    handle = reminder_looper.handle
    
    while True:
        if (handle is not None):
            if handle.when <= expected_occurrence:
                break
            
            handle.cancel()
        
        reminder_looper.handle = KOKORO.call_at(expected_occurrence, _execute_step, reminder_looper)
        break


async def reminder_looper_step(reminder_looper):
    """
    Steps the remind loop.
    
    This function is a coroutine.
    
    Parameters
    ----------
    reminder_looper : ``ReminderLooper``
    """
    # Set the current handle to `None`, so we can make sure not to overwrite it.
    handle = reminder_looper.handle
    if (handle is not None):
        reminder_looper.handle = None
        handle.cancel()
    
    interval = reminder_looper.interval_default
    try:
        await execute_remind(reminder_looper.location, reminder_looper.entries_getter, reminder_looper.notifier)
        
        interval = await request_interval(reminder_looper.location, interval, reminder_looper.interval_getter)
    finally:
        if reminder_looper.running:
            while True:
                handle = reminder_looper.handle
                expected_occurrence = monotonic() + interval
                if (handle is not None):
                    if handle.when <= expected_occurrence:
                        break
                    
                    handle.cancel()
                
                reminder_looper.handle = KOKORO.call_at(expected_occurrence, _execute_step, reminder_looper)
                break


def _execute_step(reminder_looper):
    """
    Begins executing a looper step.
    
    Parameters
    ----------
    reminder_looper : ``ReminderLooper``
    """
    Task(KOKORO, reminder_looper_step(reminder_looper))
