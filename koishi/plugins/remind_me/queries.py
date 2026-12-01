__all__ = ('remind_me_delete', 'remind_me_insert', 'remind_me_listing_get')

from scarletio import Future, Task, copy_docs, get_event_loop
from sqlalchemy import and_
from sqlalchemy.sql import asc, exists, literal, select

from ...bot_utils.models import DB_ENGINE, REMIND_ME_TABLE, remind_me_model, user_settings_model
from ...bot_utils.time import unix_time_seconds_get

from .constants import (
    NOTIFICATION_AT_DEFAULT, REMIND_ME_LISTING_BY_USER_ID_CACHE, REMIND_ME_LISTING_QUERY_TASKS,
    REMIND_NE_LISTING_BY_USER_ID_SIZE, RETRY_DELAY
)
from .remind_me import remind_me_create_from_entry


if DB_ENGINE is None:
    from itertools import count
    from ..user_settings_core import USER_SETTINGS_CACHE
    REMIND_ME_CACHE = {}
    COUNTER = iter(count(1))


LOOP = get_event_loop()


async def get_next_notification_scheduled_for():
    """
    Gets when the next notification should be executed.
    
    This function is a coroutine.
    
    Returns
    -------
    next_notification_scheduled_for : `int`
    """
    async with DB_ENGINE.connect() as connector:
        response = await connector.execute(
            select(
                [
                    remind_me_model.notification_scheduled_for,
                ],
            ).order_by(
                asc(remind_me_model.notification_scheduled_for),
            ).limit(
                1,
            ),
        )
        
        result = await response.fetchone()
    
    if (result is None):
        next_notification_scheduled_for = NOTIFICATION_AT_DEFAULT
    else:
        next_notification_scheduled_for = result[0]
    
    return next_notification_scheduled_for


if DB_ENGINE is None:
    @copy_docs(get_next_notification_scheduled_for)
    async def get_next_notification_scheduled_for():
        remind_before = unix_time_seconds_get()
        best = NOTIFICATION_AT_DEFAULT
        
        for remind_me in REMIND_ME_CACHE.values():
            notification_scheduled_for = remind_me.notification_scheduled_for
            if not (notification_scheduled_for <= remind_before):
                continue
            
            if (best == NOTIFICATION_AT_DEFAULT) or (notification_scheduled_for < best):
                best = notification_scheduled_for
        
        return best


async def get_entries_to_notify_with_connector(connector):
    """
    Gets entries which should be notified.
    
    This function is a coroutine.
    
    Parameters
    ----------
    connector : ``AsyncConnection``
        Database connector.
    
    Returns
    -------
    results : `list<sqlalchemy.engine.result.RowProxy<id: int, user_id: int, note: None | str, preferred_client_id: int>>`
    """
    # I could not figure out how to do this normally...
    response = await connector.execute(
        select(
            [
                remind_me_model.id,
                remind_me_model.user_id,
                remind_me_model.note,
                user_settings_model.preferred_client_id,
            ],
        ).where(
            and_(
                remind_me_model.notification_scheduled_for <= unix_time_seconds_get(),
                remind_me_model.user_id == user_settings_model.user_id,
            ),
        ),
    )
    
    results_0 = await response.fetchall()
    
    response = await connector.execute(
        select(
            [
                remind_me_model.id,
                remind_me_model.user_id,
                remind_me_model.note,
                literal(0).label('preferred_client_id'),
            ],
        ).where(
            and_(
                remind_me_model.notification_scheduled_for <= unix_time_seconds_get(),
                ~exists().where(remind_me_model.user_id == user_settings_model.user_id)
            ),
        ),
    )
    
    results_1 = await response.fetchall()
    
    if not results_0:
        results = results_1
    elif not results_1:
        results = results_0
    else:
        results = [*results_0, *results_1]
    
    return results



if DB_ENGINE is None:
    @copy_docs(get_entries_to_notify_with_connector)
    async def get_entries_to_notify_with_connector(connector):
        remind_before = unix_time_seconds_get()
        results = []
        
        for remind_me in REMIND_ME_CACHE.values():
            notification_scheduled_for = remind_me.notification_scheduled_for
            if not (notification_scheduled_for <= remind_before):
                continue
            
            user_settings = USER_SETTINGS_CACHE.get(remind_me.user_id, None)
            if (user_settings is None):
                preferred_client_id = 0
            else:
                preferred_client_id = user_settings.preferred_client_id
            
            results.append((
                remind_me.entry_id,
                remind_me.user_id,
                remind_me.note,
                preferred_client_id,
            ))
        
        return results


async def remind_me_delete(user_id, entry_id):
    """
    Deletes the entry.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The owner user's identifier.
    
    entry_id : `int`
        The entry's id to interact with.
    """
    async with DB_ENGINE.connect() as connector:
        await set_entry_as_notified_with_connector(connector, user_id, entry_id)


if DB_ENGINE is None:
    @copy_docs(remind_me_delete)
    async def remind_me_delete(user_id, entry_id):
        await set_entry_as_notified_with_connector(None, user_id, entry_id)


async def set_entry_as_notified_with_connector(connector, user_id, entry_id):
    """
    Sets the entry as notified.
    
    This function is a coroutine.
    
    Parameters
    ----------
    connector : ``AsyncConnection``
        Database connector.
    
    user_id : `int`
        The owner user's identifier.
    
    entry_id : `int`
        The entry's id to interact with.
    """
    await _set_entry_as_notified_with_connector(connector, entry_id)
    
    # Remove the entry from the requested ones too.
    while True:
        try:
            remind_me_listing = REMIND_ME_LISTING_BY_USER_ID_CACHE[user_id]
        except KeyError:
            break
        
        for index in range(len(remind_me_listing)):
            if remind_me_listing[index].entry_id == entry_id:
                break
        else:
            break
        
        del remind_me_listing[index]
        if not remind_me_listing:
            REMIND_ME_LISTING_BY_USER_ID_CACHE[user_id] = None
        
        break


async def _set_entry_as_notified_with_connector(connector, entry_id):
    """
    Internal function called by ``set_entry_as_notified_with_connector`` to execute the query.
    
    This function is a coroutine.
    
    Parameters
    ----------
    connector : ``AsyncConnection``
        Database connector.
    
    entry_id : `int`
        The entry's id to interact with.
    """
    await connector.execute(
        REMIND_ME_TABLE.delete().where(
            remind_me_model.id == entry_id,
        )
    )


if DB_ENGINE is None:
    @copy_docs(_set_entry_as_notified_with_connector)
    async def _set_entry_as_notified_with_connector(connector, entry_id):
        try:
            del REMIND_ME_CACHE[entry_id]
        except KeyError:
            pass


async def set_entry_as_delayed_with_connector(connector, user_id, entry_id):
    """
    Sets the entry as delayed.
    
    This function is a coroutine.
    
    Parameters
    ----------
    connector : ``AsyncConnection``
        Database connector.
    
    user_id : `int`
        The owner user's identifier.
    
    entry_id : `int`
        The entry's id to interact with.
    """
    delayed_to = unix_time_seconds_get() + RETRY_DELAY
    await _set_entry_as_delayed_with_connector(connector, entry_id, delayed_to)
    
    # Update the entry in the requested ones too.
    while True:
        try:
            remind_me_listing = REMIND_ME_LISTING_BY_USER_ID_CACHE[user_id]
        except KeyError:
            break
        
        for remind_me in remind_me_listing:
            if remind_me.entry_id == entry_id:
                remind_me.notification_scheduled_for = delayed_to
                break
        
        break


async def _set_entry_as_delayed_with_connector(connector, entry_id, delayed_to):
    """
    Internal function called by ``set_entry_as_delayed_with_connector`` to execute the query.
    
    This function is a coroutine.
    
    Parameters
    ----------
    connector : ``AsyncConnection``
        Database connector.
    
    entry_id : `int`
        The entry's id to interact with.
    
    delayed_to : `int`
        When to delay to the notification for.
    """
    await connector.execute(
        REMIND_ME_TABLE.update(
            remind_me_model.id == entry_id,
        ).values(
            notification_scheduled_for = delayed_to,
        )
    )


if DB_ENGINE is None:
    @copy_docs(_set_entry_as_delayed_with_connector)
    async def _set_entry_as_delayed_with_connector(connector, entry_id, delayed_to):
        try:
            entry = REMIND_ME_CACHE[entry_id]
        except KeyError:
            pass
        else:
            entry.notification_scheduled_for = delayed_to


async def remind_me_listing_get(user_id):
    """
    Gets a remind me listing of the given user.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The owner user to request their remind-mes of.
    
    Returns
    -------
    remind_me_listing : ``None | list<RemindMe>``
    """
    try:
        remind_me_listing = REMIND_ME_LISTING_BY_USER_ID_CACHE[user_id]
    except KeyError:
        pass
    else:
        REMIND_ME_LISTING_BY_USER_ID_CACHE.move_to_end(user_id)
        return remind_me_listing
    
    try:
        task, waiters = REMIND_ME_LISTING_QUERY_TASKS[user_id]
    except KeyError:
        waiters = []
        task = Task(LOOP, query_remind_me_listing_get(user_id, waiters))
        REMIND_ME_LISTING_QUERY_TASKS[user_id] = (task, waiters)
    
    waiter = Future(LOOP)
    waiters.append(waiter)
    return await waiter


async def query_remind_me_listing_get(user_id, waiters):
    """
    Executes a remind-me listing get query. These calls are synchronised by ``remind_me_listing_get``.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The owner user to request their remind-mes of.
    """
    try:
        remind_me_listing = await _query_remind_me_listing_get(user_id)
    except BaseException as exception:
        for waiter in waiters:
            waiter.set_exception_if_pending(exception)
        raise
    
    else:
        REMIND_ME_LISTING_BY_USER_ID_CACHE[user_id] = remind_me_listing
        if len(REMIND_ME_LISTING_BY_USER_ID_CACHE) > REMIND_NE_LISTING_BY_USER_ID_SIZE:
            del REMIND_ME_LISTING_BY_USER_ID_CACHE[next(REMIND_ME_LISTING_BY_USER_ID_CACHE)]
            
        for waiter in waiters:
            waiter.set_result_if_pending(remind_me_listing)
        
    finally:
        try:
            del REMIND_ME_LISTING_QUERY_TASKS[user_id]
        except KeyError:
            pass


async def _query_remind_me_listing_get(user_id):
    """
    Internal function called by ``query_remind_me_listing_get`` to execute the query.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The owner user to request their remind-mes of.
    
    Returns
    -------
    remind_me_listing : ``None | list<RemindMe>``
    """
    async with DB_ENGINE.connect() as connector:
        response = await connector.execute(
            select(
                [
                    remind_me_model.id,
                    remind_me_model.user_id,
                    remind_me_model.notify_at,
                    remind_me_model.notification_scheduled_for,
                    remind_me_model.note,
                ],
            ).where(
                remind_me_model.user_id == user_id,
            ).order_by(
                remind_me_model.notify_at,
            ),
        )
        
    results = await response.fetchall()
    if not results:
        remind_me_listing = None
    else:
        remind_me_listing = [remind_me_create_from_entry(entry) for entry in results]
    
    return remind_me_listing


if DB_ENGINE is None:
    @copy_docs(_query_remind_me_listing_get)
    async def _query_remind_me_listing_get(user_id):
        return None


async def _remind_me_listing_sort_key(remind_me):
    """
    Sort key used to sort elements of remind-me listings.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
        Remind me to get its sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return remind_me.notify_at


async def remind_me_insert(remind_me):
    """
    Inserts the remind-me into the database.
    
    This function is a coroutine.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
        The remind-me to insert.
    """
    if remind_me.entry_id:
        return
    
    entry_id = await _remind_me_insert(remind_me)
    remind_me.entry_id = entry_id
    
    try:
        remind_me_listing = REMIND_ME_LISTING_BY_USER_ID_CACHE[remind_me.user_id]
    except KeyError:
        pass
    else:
        if remind_me_listing is None:
            REMIND_ME_LISTING_BY_USER_ID_CACHE[remind_me.user_id] = [remind_me]
        else:
            # Find where to put the new remind-me.
            notify_at = remind_me.notify_at
            low = 0
            high = len(remind_me_listing)
            while low < high:
                mid = (low + high) >> 1
                if remind_me_listing[mid].notify_at < notify_at:
                    low = mid + 1
                else:
                    high = mid
            
            remind_me_listing.insert(low, remind_me)


async def _remind_me_insert(remind_me):
    """
    Internal function used by ``remind_me_insert``.
    
    This function is a coroutine.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
        The remind-me to insert.
    """
    async with DB_ENGINE.connect() as connector:
        response = await connector.execute(
            REMIND_ME_TABLE.insert().values(
                note = remind_me.note,
                notification_scheduled_for = remind_me.notification_scheduled_for,
                notify_at = remind_me.notify_at,
                user_id = remind_me.user_id,
            ).returning(
                remind_me_model.id,
            )
        )
        
        result = await response.fetchone()
        return result[0]


if DB_ENGINE is None:
    @copy_docs(_remind_me_insert)
    async def _remind_me_insert(remind_me):
        entry_id = next(COUNTER)
        REMIND_ME_CACHE[entry_id] = remind_me
        return entry_id
