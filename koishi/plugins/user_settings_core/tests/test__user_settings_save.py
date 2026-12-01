from collections import OrderedDict

import vampytest
from scarletio import WeakValueDictionary


from ..user_settings import user_settings_create, user_settings_create_with_specification
from ..queries import user_settings_save


async def test__user_settings_save__save_and_move():
    query_called = False
    user_id_0 = 202309250000
    user_id_1 = 202309250001
    user_settings_0 = user_settings_create_with_specification(
        user_id_0,
        notification_daily_by_waifu = 0,
    )
    user_settings_1 = user_settings_create(
        user_id_1,
    )
    
    called_with_user_settings = None
    
    async def query(user_settings):
        nonlocal query_called
        nonlocal called_with_user_settings
        
        query_called = True
        called_with_user_settings = user_settings
    
    user_settings_weak = WeakValueDictionary((
        (user_id_0, user_settings_0),
        (user_id_1, user_settings_1),
    ))
    user_settings_cache = OrderedDict((
        (user_id_0, user_settings_0),
        (user_id_1, user_settings_1),
    ))
    
    mocked = vampytest.mock_globals(
        user_settings_save,
        2,
        USER_SETTINGS_WEAK = user_settings_weak,
        USER_SETTINGS_CACHE = user_settings_cache,
        _query_user_settings_save_loop = query,
    )
    
    await mocked(user_settings_0)
    
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(called_with_user_settings, user_settings_0)
    
    vampytest.assert_eq(
        {*user_settings_weak.items()},
        {(user_id_1, user_settings_1), (user_id_0, user_settings_0)},
    )
    
    vampytest.assert_eq(
        [*user_settings_cache.items()],
        [(user_id_1, user_settings_1), (user_id_0, user_settings_0)],
    )
