from collections import OrderedDict

import vampytest
from scarletio import WeakValueDictionary

from ..user_settings import user_settings_create, user_settings_create_with_specification
from ..queries import user_settings_get


async def test__user_settings_get__cache_hit():
    query_called = False
    
    user_id = 202309240050
    user_settings = user_settings_create_with_specification(
        user_id,
        notification_daily_by_waifu = 0,
    )
    
    async def query(user_id):
        nonlocal query_called
        query_called = True
        return None
    
    user_settings_weak = WeakValueDictionary((
        (user_id, user_settings),
    ))
    user_settings_cache = OrderedDict((
        (user_id, user_settings),
    ))
    
    mocked = vampytest.mock_globals(
        user_settings_get,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_one = query,
    )
    
    output = await mocked(user_id)
    
    vampytest.assert_eq(output, user_settings)
    
    vampytest.assert_false(query_called)


async def test__user_settings_get__database_hit_value():
    query_called = False
    called_with_user_id = 0
    
    user_id = 202309240051
    user_settings = user_settings_create_with_specification(
        user_id,
        notification_daily_by_waifu = 0,
    )
    
    async def query(user_id):
        nonlocal query_called
        nonlocal called_with_user_id
        nonlocal user_settings
        
        query_called = True
        called_with_user_id = user_id
        
        return user_settings
    
    user_settings_weak = WeakValueDictionary()
    user_settings_cache = OrderedDict()
    
    mocked = vampytest.mock_globals(
        user_settings_get,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_one = query,
    )
    
    output = await mocked(user_id)
    
    vampytest.assert_eq(output, user_settings)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_id, user_id)
    
    vampytest.assert_eq({*user_settings_weak.items()}, {(user_id, user_settings)})
    vampytest.assert_eq([*user_settings_cache.items()], [(user_id, user_settings)])


async def test__user_settings_get__database_hit_none():
    query_called = False
    called_with_user_id = 0
    
    user_id = 202309240052
    user_settings = None
    user_settings_expected = user_settings_create(user_id)
    
    async def query(user_id):
        nonlocal query_called
        nonlocal called_with_user_id
        nonlocal user_settings
        
        query_called = True
        called_with_user_id = user_id
        
        return user_settings
    
    user_settings_weak = WeakValueDictionary()
    user_settings_cache = OrderedDict()
    
    mocked = vampytest.mock_globals(
        user_settings_get,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_get_one = query,
    )
    
    output = await mocked(user_id)
    
    vampytest.assert_eq(output, user_settings_expected)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_id, user_id)
    
    vampytest.assert_eq({*user_settings_weak.items()}, {(user_id, user_settings_expected)})
    vampytest.assert_eq([*user_settings_cache.items()], [(user_id, user_settings_expected)])
