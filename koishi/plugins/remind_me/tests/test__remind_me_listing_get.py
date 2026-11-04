from collections import OrderedDict

import vampytest
from scarletio import Task, get_event_loop, skip_ready_cycle

from ..queries import remind_me_listing_get
from ..remind_me import remind_me_create, remind_me_create_from_entry


async def test__remind_me_listing_get__cached():
    user_id_0 = 202610310010
    user_id_1 = 202610310011
    
    async def query_remind_me_listing_get__patched(user_id, waiters):
        raise RuntimeError
    
    
    remind_me_0 = remind_me_create(user_id_0, 1000000, None)
    remind_me_1 = remind_me_create(user_id_1, 1000000, None)
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id_0, [remind_me_0]),
        (user_id_1, [remind_me_1]),
    ])
    
    mocked = vampytest.mock_globals(
        remind_me_listing_get,
        query_remind_me_listing_get = query_remind_me_listing_get__patched,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
    )
    
    output = await mocked(user_id_0)
    vampytest.assert_instance(output, list, nullable = True)
    vampytest.assert_eq(output, [remind_me_0])
    
    vampytest.assert_eq(
        [*remind_me_listing_by_user_id_cache.keys()],
        [user_id_1, user_id_0],
    )


async def test__remind_me_listing_get__request():
    entry_id = 6
    note = 'hey mister'
    notify_at = 1000000
    notification_scheduled_for = 1000001
    user_id = 202610310012
    
    remind_me_listing = None
    remind_me_listing_by_user_id_cache = {}
    remind_me_query_tasks = {}
    
    entry = {
        'id': entry_id,
        'note': note,
        'notification_scheduled_for': notification_scheduled_for,
        'notify_at': notify_at,
        'user_id': user_id,
    }
    
    async def query_remind_me_listing_get__patched(input_user_id):
        nonlocal entry
        nonlocal user_id
        nonlocal remind_me_listing
        
        remind_me_listing = [remind_me_create_from_entry(entry)]
        return remind_me_listing
    
    
    mocked = vampytest.mock_globals(
        remind_me_listing_get,
        4,
        _query_remind_me_listing_get = query_remind_me_listing_get__patched,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        REMIND_ME_LISTING_QUERY_TASKS = remind_me_query_tasks,
    )
    
    task_0 = None
    task_1 = None
    try:
        loop = get_event_loop()
        task_0 = Task(loop, mocked(user_id))
        task_0.apply_timeout(0.1)
        task_1 = Task(loop, mocked(user_id))
        task_1.apply_timeout(0.1)
        
        vampytest.assert_eq(
            [*remind_me_listing_by_user_id_cache.keys()],
            [],
        )
        
        vampytest.assert_false(remind_me_query_tasks)
        
        await skip_ready_cycle()
        
        vampytest.assert_true(remind_me_query_tasks)
        
        output_0 = await task_0
        output_1 = await task_1
        
        vampytest.assert_is_not(remind_me_listing, None)
        vampytest.assert_eq(output_0, remind_me_listing)
        vampytest.assert_eq(output_1, remind_me_listing)
        
        vampytest.assert_eq([*remind_me_listing_by_user_id_cache.items()], [(user_id, remind_me_listing)])
        vampytest.assert_false(remind_me_query_tasks)
    finally:        
        if (task_0 is not None):
            task_0.cancel()
        
        if (task_1 is not None):
            task_1.cancel()
