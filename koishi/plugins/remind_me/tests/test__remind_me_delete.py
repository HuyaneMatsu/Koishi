from collections import OrderedDict

import vampytest

from ..queries import remind_me_delete
from ..remind_me import remind_me_create


async def test__remind_me_delete():
    user_id = 202611010010
    entry_id = 56
    query_called = False
    
    entry_0 = remind_me_create(user_id, 1000000, None)
    entry_0.entry_id = entry_id
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id, [entry_0]),
    ])
    
    async def set_entry_as_notified_with_connector__patched(input_connector, input_entry_id):
        nonlocal entry_id
        nonlocal query_called
        vampytest.assert_eq(input_entry_id, entry_id)
        query_called = True
        
    
    mocked = vampytest.mock_globals(
        remind_me_delete,
        2,
        _set_entry_as_notified_with_connector = set_entry_as_notified_with_connector__patched,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        
    )
    
    await mocked(user_id, entry_id)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq([*remind_me_listing_by_user_id_cache.items()], [(user_id, None)])
