from collections import OrderedDict

import vampytest

from ..queries import set_entry_as_notified_with_connector
from ..remind_me import remind_me_create


async def test__set_entry_as_notified_with_connector():
    user_id = 202610310002
    connector = object()
    entry_id = 56
    query_called = False
    
    entry_0 = remind_me_create(user_id, 1000000, None)
    entry_0.entry_id = entry_id
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id, [entry_0]),
    ])
    
    async def set_entry_as_notified_with_connector__patched(input_connector, input_entry_id):
        nonlocal connector
        nonlocal entry_id
        nonlocal query_called
        vampytest.assert_is(input_connector, connector)
        vampytest.assert_eq(input_entry_id, entry_id)
        query_called = True
        
    
    mocked = vampytest.mock_globals(
        set_entry_as_notified_with_connector,
        _set_entry_as_notified_with_connector = set_entry_as_notified_with_connector__patched,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        
    )
    
    await mocked(connector, user_id, entry_id)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq([*remind_me_listing_by_user_id_cache.items()], [(user_id, None)])
