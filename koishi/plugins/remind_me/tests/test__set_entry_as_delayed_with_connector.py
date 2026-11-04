from collections import OrderedDict

import vampytest

from ..constants import RETRY_DELAY
from ..queries import set_entry_as_delayed_with_connector
from ..remind_me import remind_me_create


async def test__set_entry_as_delayed_with_connector():
    user_id = 202610310004
    connector = object()
    entry_id = 56
    query_called = False
    now = 1000020
    
    entry_0 = remind_me_create(user_id, 1000000, None)
    entry_0.entry_id = entry_id
    
    remind_me_listing_by_user_id_cache = OrderedDict([
        (user_id, [entry_0]),
    ])
    
    async def set_entry_as_delayed_with_connector__patched(input_connector, input_entry_id, input_delayed_to):
        nonlocal connector
        nonlocal entry_id
        nonlocal query_called
        nonlocal now
        vampytest.assert_is(input_connector, connector)
        vampytest.assert_eq(input_entry_id, entry_id)
        vampytest.assert_eq(input_delayed_to, now + RETRY_DELAY)
        query_called = True
    
    
    def unix_time_seconds_get__patched():
        nonlocal now
        return now
    
    
    mocked = vampytest.mock_globals(
        set_entry_as_delayed_with_connector,
        _set_entry_as_delayed_with_connector = set_entry_as_delayed_with_connector__patched,
        REMIND_ME_LISTING_BY_USER_ID_CACHE = remind_me_listing_by_user_id_cache,
        unix_time_seconds_get = unix_time_seconds_get__patched,
        
    )
    
    await mocked(connector, user_id, entry_id)
    
    vampytest.assert_true(query_called)
    vampytest.assert_eq(entry_0.notification_scheduled_for, now + RETRY_DELAY)
