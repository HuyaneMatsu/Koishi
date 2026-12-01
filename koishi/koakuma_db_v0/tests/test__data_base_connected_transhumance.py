from io import BytesIO

import vampytest

from ..data_base_connected import (
    data_base_create, data_base_connected_entry_create, data_base_connected_save, data_base_connected_transhumance
)
from ..data_types import ENTRY_ID, STRING, UINT64
from ..structure import EntryStructure

from .helpers import TestEntry


async def test__data_base_connected_transhumance__same():
    entry_type = TestEntry
    start_position = 0
    
    file_path_0 = '/tmp/test_0.kdb'
    sync_io_0 = BytesIO()
    
    file_path_1 = '/tmp/test_1.kdb'
    sync_io_1 = BytesIO()
    
    def open_and_write_initial_data_sync_patched_0(input_file_path, input_position, initial_data):
        nonlocal file_path_0, sync_io_0, sync_io_1
        if input_file_path == file_path_0:
            sync_io = sync_io_0
        else:
            sync_io = sync_io_1
        
        sync_io.seek(0)
        sync_io.write(initial_data)
        return sync_io
    
    
    mocked = vampytest.mock_globals(
        data_base_create,
        _open_and_write_initial_data_sync = open_and_write_initial_data_sync_patched_0,
    )
    
    data_base_connected_0 = await mocked(file_path_0, entry_type, start_position)
    data_base_connected_entry_create(data_base_connected_0, (('name', 'shrimp'), ('value', 517)))
    data_base_connected_entry_create(data_base_connected_0, (('name', 'fry'), ('value', 518)))
    await data_base_connected_save(data_base_connected_0)
    
    data_base_connected_1 = await mocked(file_path_1, entry_type, start_position)
    data_base_connected_transhumance(data_base_connected_0, data_base_connected_1, None)
    await data_base_connected_save(data_base_connected_1)
    
    sync_io_0.seek(0)
    sync_io_1.seek(0)
    vampytest.assert_eq(sync_io_0.getvalue(), sync_io_1.getvalue())
    
    vampytest.assert_eq(data_base_connected_0.end_position, data_base_connected_1.end_position)
    vampytest.assert_eq(data_base_connected_0.entries, data_base_connected_1.entries)
    vampytest.assert_eq(data_base_connected_0.spaces, data_base_connected_1.spaces)
    vampytest.assert_eq(data_base_connected_0.entry_count_created, data_base_connected_1.entry_count_created)
    vampytest.assert_eq(data_base_connected_0.entry_count_allocated, data_base_connected_1.entry_count_allocated)


async def test__data_base_connected_transhumance__mismatch():
    class TestEntryOther(metaclass = EntryStructure):
        id = ENTRY_ID
        name = STRING
        weight = UINT64

    entry_type_0 = TestEntry
    entry_type_1 = TestEntryOther
    start_position = 0
    
    file_path_0 = '/tmp/test_0.kdb'
    sync_io_0 = BytesIO()
    
    file_path_1 = '/tmp/test_1.kdb'
    sync_io_1 = BytesIO()
    
    file_path_2 = '/tmp/test_2.kdb'
    sync_io_2 = BytesIO()
    
    def open_and_write_initial_data_sync_patched_0(input_file_path, input_position, initial_data):
        nonlocal file_path_0, file_path_1, sync_io_0, sync_io_1, sync_io_2
        if input_file_path == file_path_0:
            sync_io = sync_io_0
        elif input_file_path == file_path_1:
            sync_io = sync_io_1
        else:
            sync_io = sync_io_2
        
        sync_io.seek(0)
        sync_io.write(initial_data)
        return sync_io
    
    
    mocked = vampytest.mock_globals(
        data_base_create,
        _open_and_write_initial_data_sync = open_and_write_initial_data_sync_patched_0,
    )
    
    data_base_connected_0 = await mocked(file_path_0, entry_type_0, start_position)
    data_base_connected_entry_create(data_base_connected_0, (('name', 'shrimp'), ('value', 517)))
    data_base_connected_entry_create(data_base_connected_0, (('name', 'fry'), ('value', 518)))
    await data_base_connected_save(data_base_connected_0)
    
    data_base_connected_1 = await mocked(file_path_1, entry_type_1, start_position)
    data_base_connected_entry_create(data_base_connected_1, (('name', 'shrimp'), ('weight', 0)))
    data_base_connected_entry_create(data_base_connected_1, (('name', 'fry'), ('weight', 0)))
    await data_base_connected_save(data_base_connected_1)
    
    data_base_connected_2 = await mocked(file_path_2, entry_type_1, start_position)
    data_base_connected_transhumance(data_base_connected_0, data_base_connected_2, None)
    await data_base_connected_save(data_base_connected_2)
    
    sync_io_1.seek(0)
    sync_io_2.seek(0)
    vampytest.assert_eq(sync_io_1.getvalue(), sync_io_2.getvalue())
    
    vampytest.assert_eq(data_base_connected_1.end_position, data_base_connected_2.end_position)
    vampytest.assert_eq(data_base_connected_1.entries, data_base_connected_2.entries)
    vampytest.assert_eq(data_base_connected_1.spaces, data_base_connected_2.spaces)
    vampytest.assert_eq(data_base_connected_0.entry_count_created, data_base_connected_2.entry_count_created)
    vampytest.assert_eq(data_base_connected_0.entry_count_allocated, data_base_connected_2.entry_count_allocated)


async def test__data_base_connected_transhumance__transition():
    class TestEntryOther(metaclass = EntryStructure):
        id = ENTRY_ID
        name = STRING
        weight = UINT64

    entry_type_0 = TestEntry
    entry_type_1 = TestEntryOther
    start_position = 0
    
    file_path_0 = '/tmp/test_0.kdb'
    sync_io_0 = BytesIO()
    
    file_path_1 = '/tmp/test_1.kdb'
    sync_io_1 = BytesIO()
    
    file_path_2 = '/tmp/test_2.kdb'
    sync_io_2 = BytesIO()
    
    def open_and_write_initial_data_sync_patched_0(input_file_path, input_position, initial_data):
        nonlocal file_path_0, file_path_1, sync_io_0, sync_io_1, sync_io_2
        if input_file_path == file_path_0:
            sync_io = sync_io_0
        elif input_file_path == file_path_1:
            sync_io = sync_io_1
        else:
            sync_io = sync_io_2
        
        sync_io.seek(0)
        sync_io.write(initial_data)
        return sync_io
    
    
    mocked = vampytest.mock_globals(
        data_base_create,
        _open_and_write_initial_data_sync = open_and_write_initial_data_sync_patched_0,
    )
    
    data_base_connected_0 = await mocked(file_path_0, entry_type_0, start_position)
    data_base_connected_entry_create(data_base_connected_0, (('name', 'shrimp'), ('value', 517)))
    data_base_connected_entry_create(data_base_connected_0, (('name', 'fry'), ('value', 518)))
    await data_base_connected_save(data_base_connected_0)
    
    data_base_connected_1 = await mocked(file_path_1, entry_type_1, start_position)
    data_base_connected_entry_create(data_base_connected_1, (('name', 'shrimp'), ('weight', 517)))
    data_base_connected_entry_create(data_base_connected_1, (('name', 'fry'), ('weight', 518)))
    await data_base_connected_save(data_base_connected_1)
    
    data_base_connected_2 = await mocked(file_path_2, entry_type_1, start_position)
    data_base_connected_transhumance(
        data_base_connected_0,
        data_base_connected_2,
        (
            ('weight', lambda entry: entry.value),
        ),
    )
    await data_base_connected_save(data_base_connected_2)
    
    sync_io_1.seek(0)
    sync_io_2.seek(0)
    vampytest.assert_eq(sync_io_1.getvalue(), sync_io_2.getvalue())
    
    vampytest.assert_eq(data_base_connected_1.end_position, data_base_connected_2.end_position)
    vampytest.assert_eq(data_base_connected_1.entries, data_base_connected_2.entries)
    vampytest.assert_eq(data_base_connected_1.spaces, data_base_connected_2.spaces)
    vampytest.assert_eq(data_base_connected_0.entry_count_created, data_base_connected_2.entry_count_created)
    vampytest.assert_eq(data_base_connected_0.entry_count_allocated, data_base_connected_2.entry_count_allocated)
