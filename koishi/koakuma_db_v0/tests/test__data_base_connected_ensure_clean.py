from io import BytesIO

import vampytest
from scarletio import get_event_loop

from ..data_base_connected import (
    data_base_connected_create, data_base_connected_ensure_clean, data_base_connected_entry_create,
    data_base_connected_entry_delete, data_base_connected_save
)

from .helpers import TestEntryDifferent


async def test__data_base_connected_ensure_clean():
    file_path = '/tmp/test.kdb'
    entry_type = TestEntryDifferent
    event_loop = get_event_loop()
    sync_io = BytesIO()
    sync_io.write(b'\000' * 50)
    start_position = 0
    end_position = 50
    entry_count_allocated = 0
    entry_count_created = 0
    entries = {}
    spaces = {}
    
    data_base_connected = data_base_connected_create(
        file_path,
        entry_type,
        event_loop,
        sync_io,
        start_position,
        end_position,
        entry_count_allocated,
        entry_count_created,
        entries,
        spaces,
    )
    
    entry_0 = data_base_connected_entry_create(data_base_connected, None)
    entry_1 = data_base_connected_entry_create(data_base_connected, None)
    
    await data_base_connected_save(data_base_connected)
    
    data_base_connected_entry_delete(data_base_connected, entry_0)
    data_base_connected_entry_delete(data_base_connected, entry_1)
    
    await data_base_connected_save(data_base_connected)
    
    data_base_connected_ensure_clean(data_base_connected)
    
    await data_base_connected_save(data_base_connected)
    
    sync_io.seek(end_position)
    vampytest.assert_eq(
        sync_io.read(34),
        b''.join([
            (128 | 16).to_bytes(1, 'little'),
            b'\000' * 16,
            (128 | 16).to_bytes(1, 'little'),
            b'\000' * 16,
        ])
    )
