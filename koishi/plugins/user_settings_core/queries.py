__all__ = ('user_settings_get', 'user_settings_get_many', 'user_settings_save')

from itertools import count

from scarletio import Future, Task, copy_docs, get_event_loop, shield

from ...bot_utils.models import DB_ENGINE, USER_SETTINGS_TABLE, user_settings_model

from .constants import USER_SETTINGS_CACHE, USER_SETTINGS_CACHE_MAX_SIZE, USER_SETTINGS_WEAK
from .helpers import pack_preferred_touhou_character_id_listing
from .user_settings import user_settings_create, user_settings_create_from_entry, user_settings_collect_modifications


if (DB_ENGINE is None):
    COUNTER = iter(count(1))


EVENT_LOOP = get_event_loop()

USER_SETTINGS_GET_QUERY_TASK = {}
USER_SETTINGS_SAVE_TASKS = {}


async def user_settings_get(user_id):
    """
    Gets user settings for the given user identifier.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The user identifier to request the settings for.
    
    Returns
    -------
    user_settings : ``UserSettings``
    """
    try:
        user_settings = USER_SETTINGS_WEAK[user_id]
    except KeyError:
        pass
    else:
        try:
            USER_SETTINGS_CACHE.move_to_end(user_id)
        except KeyError:
            USER_SETTINGS_CACHE[user_id] = user_settings
        return user_settings
    
    try:
        query_task, futures = USER_SETTINGS_GET_QUERY_TASK[user_id]
    except KeyError:
        futures = []
        task = Task(EVENT_LOOP, query_user_settings_get_one(user_id, futures))
        USER_SETTINGS_GET_QUERY_TASK[user_id] = (task, futures)
    else:
        future = Future(EVENT_LOOP)
        futures.append(future)
    
    future = Future(EVENT_LOOP)
    futures.append(future)
    return await future


async def query_user_settings_get_one(user_id, futures):
    """
    Queries user settings for the given user identifier.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_id : `int`
        The user identifier to request the settings for.
    """
    try:
        user_settings = await _query_user_settings_get_one(user_id)
        if (user_settings is None):
            user_settings = user_settings_create(user_id)
        
        USER_SETTINGS_WEAK[user_id] = user_settings
        USER_SETTINGS_CACHE[user_id] = user_settings
        
        if len(USER_SETTINGS_CACHE) > USER_SETTINGS_CACHE_MAX_SIZE:
            del USER_SETTINGS_CACHE[next(iter(USER_SETTINGS_CACHE))]
        
        for future in futures:
            future.set_result_if_pending(user_settings)
    finally:
        try:
            del USER_SETTINGS_GET_QUERY_TASK[user_id]
        except KeyError:
            pass


async def user_settings_get_many(user_ids):
    """
    Gets user settings for the given user identifiers.
    
    This function is a coroutine.
    
    Parameters
    ----------
    user_ids : `list<int>`
        The user identifiers to request the settings for.
    
    Returns
    -------
    user_settings_listing : ``list<UserSettings>``
    """
    user_settings_listing = []
    
    misses_0 = None
    for user_id in user_ids:
        try:
            user_settings = USER_SETTINGS_WEAK[user_id]
        except KeyError:
            if misses_0 is None:
                misses_0 = []
            
            misses_0.append(user_id)
        else:
            try:
                USER_SETTINGS_CACHE.move_to_end(user_id)
            except KeyError:
                USER_SETTINGS_CACHE[user_id] = user_settings
            user_settings_listing.append(user_settings)
    
    if misses_0 is not None:
        futures_collected = []
        misses_1 = None
        for user_id in misses_0:
            try:
                query_task, futures = USER_SETTINGS_GET_QUERY_TASK[user_id]
            except KeyError:
                if misses_1 is None:
                    misses_1 = []
                misses_1.append(user_id)
            else:
                future = Future(EVENT_LOOP)
                futures.append(future)
                futures_collected.append(future)
        
        if (misses_1 is not None):
            if len(misses_1) == 1:
                user_id = misses_1[0]
                futures = []
                task = Task(EVENT_LOOP, query_user_settings_get_one(user_id, futures))
                USER_SETTINGS_GET_QUERY_TASK[user_id] = (task, futures)
                future = Future(EVENT_LOOP)
                futures.append(future)
                futures_collected.append(future)
            
            else:
                future_resolution = [[] for _ in misses_1]
                task = Task(EVENT_LOOP, query_user_settings_get_many(misses_1, future_resolution))
                for user_id, futures in zip(misses_1, future_resolution):
                    USER_SETTINGS_GET_QUERY_TASK[user_id] = (task, futures)
                    future = Future(EVENT_LOOP)
                    futures.append(future)
                    futures_collected.append(future)
        
        try:
            for future in futures_collected:
                user_settings = await future
                user_settings_listing.append(user_settings)
        except:
            for future in futures_collected:
                future.cancel()
    
    return user_settings_listing 


async def query_user_settings_get_many(user_ids, future_resolution):
    """
    Queries user settings for the given user identifiers.
    
    Parameters
    ----------
    user_ids : `int`
    future_resolution : ``list<list<Future>>`
    """
    try:
        user_settings_listing = await _query_user_settings_get_many(user_ids)
        
        for user_id, futures in zip(user_ids, future_resolution):
            if user_settings_listing is None:
                user_settings = None
            else:
                for user_settings in user_settings_listing:
                    if user_settings.user_id == user_id:
                        break
                else:
                    user_settings = None
            
            if user_settings is None:
                user_settings = user_settings_create(user_id)
            
            USER_SETTINGS_WEAK[user_id] = user_settings
            USER_SETTINGS_CACHE[user_id] = user_settings
            
            if len(USER_SETTINGS_CACHE) > USER_SETTINGS_CACHE_MAX_SIZE:
                del USER_SETTINGS_CACHE[next(iter(USER_SETTINGS_CACHE))]
            
            for future in futures:
                future.set_result_if_pending(user_settings)
            
    finally:
        for user_id in user_ids:
            try:
                del USER_SETTINGS_GET_QUERY_TASK[user_id]
            except KeyError:
                pass


async def _query_user_settings_get_one(user_id):
    """
    Directly queries from the data base.
    
    Parameters
    ----------
    user_id : `int`
    
    Returns
    -------
    user_settings : ``None | UserSettings``
    """
    async with DB_ENGINE.connect() as connector:
        response = await connector.execute(
            USER_SETTINGS_TABLE.select().where(
                user_settings_model.user_id == user_id,
            )
        )
        
        entry = await response.fetchone()
        if entry is None:
            result = None
        else:
            result = user_settings_create_from_entry(entry)
        
        return result


if DB_ENGINE is None:
    @copy_docs(_query_user_settings_get_one)
    async def _query_user_settings_get_one(user_id):
        return None


async def _query_user_settings_get_many(user_ids):
    """
    Directly queries from the data base.
    
    Parameters
    ----------
    user_ids : `list<int>`
    
    Returns
    -------
    user_settings : ``None | UserSettings``
    """
    async with DB_ENGINE.connect() as connector:
        response = await connector.execute(
            USER_SETTINGS_TABLE.select().where(
                user_settings_model.user_id.in_(
                    user_ids,
                ),
            )
        )
        
        if not response.rowcount:
            results = None
        else:
            entries = await response.fetchall()
            results = [user_settings_create_from_entry(entry) for entry in entries]
        
        return results


if DB_ENGINE is None:
    @copy_docs(_query_user_settings_get_many)
    async def _query_user_settings_get_many(user_id):
        return None


async def user_settings_save(user_settings):
    """
    Saves the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    """
    user_id = user_settings.user_id
    try:
        USER_SETTINGS_CACHE.move_to_end(user_id)
    except KeyError:
        USER_SETTINGS_CACHE[user_id] = user_settings
    
    try:
        task = USER_SETTINGS_SAVE_TASKS[user_id]
    except KeyError:
        USER_SETTINGS_SAVE_TASKS[user_id] = task = Task(EVENT_LOOP, query_user_settings_save_loop(user_settings))
    
    await shield(task, EVENT_LOOP)


async def query_user_settings_save_loop(user_settings):
    """
    Saves in a loop until finished.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    """
    try:
        await _query_user_settings_save_loop(user_settings)
    finally:
        try:
            del USER_SETTINGS_SAVE_TASKS[user_settings.user_id]
        except KeyError:
            pass


async def _query_user_settings_save_loop(user_settings):
    """
    Executes the actually query to save the user settings. Loops until there is nothing else to modify.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    """
    async with DB_ENGINE.connect() as connector:
        entry_id = user_settings.entry_id
        # If the entry is new, insert it.
        if (entry_id == 0):
            user_settings.modification_flags = 0
            response = await connector.execute(
                USER_SETTINGS_TABLE.insert().values(
                    user_id = user_settings.user_id,
                    
                    feature_flags = user_settings.feature_flags,
                    notification_flags = user_settings.notification_flags,
                    preferred_client_id = user_settings.preferred_client_id,
                    preferred_image_source = user_settings.preferred_image_source,
                    preferred_touhou_character_id_listing_data = pack_preferred_touhou_character_id_listing(
                        user_settings.preferred_touhou_character_id_listing
                    ),
                ).returning(
                    user_settings_model.id,
                )
            )
            
            result = await response.fetchone()
            user_settings.entry_id = result[0]
        
        while True:
            modifications = user_settings_collect_modifications(user_settings)
            if (modifications is None):
                break
            
            await connector.execute(
                USER_SETTINGS_TABLE.update(
                    user_settings_model.id == entry_id,
                ).values(
                    **modifications
                )
            )
            continue


if (DB_ENGINE is None):
    @copy_docs(_query_user_settings_save_loop)
    async def _query_user_settings_save_loop(user_settings):
        user_settings.modification_flags = 0
        if not user_settings.entry_id:
            user_settings.entry_id = next(COUNTER)
