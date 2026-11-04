from collections import OrderedDict

import vampytest

from ..queries import remind_me_insert
from ..remind_me import remind_me_create


async def test__remind_me_insert__user_not_cached():
    user_id = 202610310020
    entry_id = 56
    query_called = False
    now = 1000000
    
    remind_me = remind_me_create(user_id, now, None)
    
    remind_me_listing_by_user_id_cache = OrderedDict()
    
    async def remind_me_insert__patched(input_remind_me):
        nonlocal remind_me
        nonlocal entry_id
        nonlocal query_called
        vampytest.assert_is(input_remind_me, remind_me)
        query_called = True
        return entry_id
    
    mocked = vampytest.mock_globals(
        remind_me_insert,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        _remind_me_insert = remind_me_insert__patched,
    )
    
    await mocked(remind_me)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(remind_me.entry_id, entry_id)
    vampytest.assert_eq([*remind_me_listing_by_user_id_cache.items()], [])


async def test__remind_me_insert__user_cached_none():
    user_id = 202610310021
    entry_id = 56
    query_called = False
    now = 1000000
    
    remind_me = remind_me_create(user_id, now, None)
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id, None),
    ])
    
    async def remind_me_insert__patched(input_remind_me):
        nonlocal remind_me
        nonlocal entry_id
        nonlocal query_called
        vampytest.assert_is(input_remind_me, remind_me)
        query_called = True
        return entry_id
    
    mocked = vampytest.mock_globals(
        remind_me_insert,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        _remind_me_insert = remind_me_insert__patched,
    )
    
    await mocked(remind_me)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(remind_me.entry_id, entry_id)
    vampytest.assert_eq([*remind_me_listing_by_user_id_cache.items()], [(user_id, [remind_me])])


async def test__remind_me_insert__user_cached_filled():
    user_id = 202610310022
    entry_id = 56
    query_called = False
    now = 1000000
    
    remind_me_0 = remind_me_create(user_id, now +  0, None)
    remind_me_1 = remind_me_create(user_id, now + 10, None)
    remind_me_2 = remind_me_create(user_id, now + 20, None)
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id, [remind_me_0, remind_me_2]),
    ])
    
    async def remind_me_insert__patched(input_remind_me):
        nonlocal remind_me_1
        nonlocal entry_id
        nonlocal query_called
        vampytest.assert_is(input_remind_me, remind_me_1)
        query_called = True
        return entry_id
    
    mocked = vampytest.mock_globals(
        remind_me_insert,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        _remind_me_insert = remind_me_insert__patched,
    )
    
    await mocked(remind_me_1)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(remind_me_1.entry_id, entry_id)
    vampytest.assert_eq(
        [*remind_me_listing_by_user_id_cache.items()],
        [(user_id, [remind_me_0, remind_me_1, remind_me_2])],
    )
