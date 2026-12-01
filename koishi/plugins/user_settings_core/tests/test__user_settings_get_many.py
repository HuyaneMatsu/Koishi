from collections import OrderedDict

import vampytest
from scarletio import WeakValueDictionary

from ..user_settings import user_settings_create, user_settings_create_with_specification
from ..queries import user_settings_get_many


async def test__user_settings_get_many__cache_hit():
    query_called = False
    
    user_id_0 = 202309240070
    user_id_1 = 202309240071
    
    user_settings_0 = user_settings_create_with_specification(
        user_id_0,
        notification_daily_by_waifu = 0,
    )
    user_settings_1 = user_settings_create_with_specification(
        user_id_1,
        notification_proposal = 0,
    )
    
    async def query(user_ids):
        nonlocal query_called
        query_called = True
        return None
    
    user_settings_weak = WeakValueDictionary((
        (user_id_0, user_settings_0),
        (user_id_1, user_settings_1),
    ))
    user_settings_cache = OrderedDict((
        (user_id_0, user_settings_0),
        (user_id_1, user_settings_1),
    ))
    
    mocked = vampytest.mock_globals(
        user_settings_get_many,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_many = query,
    )
    
    output = await mocked([user_id_0, user_id_1])
    
    vampytest.assert_eq(output, [user_settings_0, user_settings_1])
    
    vampytest.assert_false(query_called)


async def test__user_settings_get_many__database_hit_value():
    query_called = False
    called_with_user_ids = None
    
    user_id_0 = 202309240072
    user_id_1 = 202309240073
    
    user_settings_0 = user_settings_create_with_specification(
        user_id_0,
        notification_daily_by_waifu = 0,
    )
    user_settings_1 = user_settings_create_with_specification(
        user_id_1,
        notification_proposal = 0,
    )
    
    async def query(user_ids):
        nonlocal query_called
        nonlocal called_with_user_ids
        nonlocal user_settings_0
        nonlocal user_settings_1
        
        query_called = True
        called_with_user_ids = user_ids
        
        return [user_settings_0, user_settings_1]
    
    user_settings_weak = WeakValueDictionary()
    user_settings_cache = OrderedDict()
    
    mocked = vampytest.mock_globals(
        user_settings_get_many,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_many = query,
    )
    
    output = await mocked([user_id_0, user_id_1])
    
    vampytest.assert_eq(output, [user_settings_0, user_settings_1])
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_ids, [user_id_0, user_id_1])
    
    vampytest.assert_eq(
        {*user_settings_weak.items()},
        {(user_id_0, user_settings_0), (user_id_1, user_settings_1)},
    )
    vampytest.assert_eq(
        [*user_settings_cache.items()],
        [(user_id_0, user_settings_0), (user_id_1, user_settings_1)],
    )


async def test__user_settings_get_many__database_hit_none():
    query_called = False
    called_with_user_ids = 0
    
    user_id_0 = 202309240074
    user_id_1 = 202309240075
    
    user_settings_expected_0 = user_settings_create(user_id_0)
    user_settings_expected_1 = user_settings_create(user_id_1)
    
    async def query(user_ids):
        nonlocal query_called
        nonlocal called_with_user_ids
        nonlocal user_id_0
        nonlocal user_id_1
        
        query_called = True
        called_with_user_ids = user_ids
        
        return None
    
    user_settings_weak = WeakValueDictionary()
    user_settings_cache = OrderedDict()
    
    mocked = vampytest.mock_globals(
        user_settings_get_many,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_many = query,
    )
    
    output = await mocked([user_id_0, user_id_1])
    
    vampytest.assert_eq(output, [user_settings_expected_0, user_settings_expected_1])
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_ids, [user_id_0, user_id_1])
    
    vampytest.assert_eq(
        {*user_settings_weak.items()},
        {(user_id_0, user_settings_expected_0), (user_id_1, user_settings_expected_1)},
    )
    vampytest.assert_eq(
        [*user_settings_cache.items()],
        [(user_id_0, user_settings_expected_0), (user_id_1, user_settings_expected_1)],
    )


async def test__user_settings_get_many__mixed_hit_value():
    query_called = False
    called_with_user_ids = None
    
    user_id_0 = 202309240076
    user_id_1 = 202309240077
    user_id_2 = 202309240078
    
    user_settings_0 = user_settings_create_with_specification(
        user_id_0,
        notification_daily_by_waifu = 0,
    )
    user_settings_1 = user_settings_create_with_specification(
        user_id_1,
        notification_proposal = 0,
    )
    user_settings_2 = user_settings_create(
        user_id_2,
    )
    
    async def query(user_ids):
        nonlocal query_called
        nonlocal called_with_user_ids
        nonlocal user_settings_1
        
        query_called = True
        called_with_user_ids = user_ids
        
        return [user_settings_1, user_settings_2]
    
    user_settings_weak = WeakValueDictionary((
        (user_id_0, user_settings_0),
    ))
    user_settings_cache = OrderedDict((
        (user_id_0, user_settings_0),
    ))
    
    mocked = vampytest.mock_globals(
        user_settings_get_many,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_many = query,
    )
    
    output = await mocked([user_id_0, user_id_1, user_id_2])
    
    vampytest.assert_eq(output, [user_settings_0, user_settings_1, user_settings_2])
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_ids, [user_id_1, user_id_2])
    
    vampytest.assert_eq(
        {*user_settings_weak.items()},
        {(user_id_0, user_settings_0), (user_id_1, user_settings_1), (user_id_2, user_settings_2)},
    )
    vampytest.assert_eq(
        [*user_settings_cache.items()],
        [(user_id_0, user_settings_0), (user_id_1, user_settings_1), (user_id_2, user_settings_2)],
    )
