import vampytest
from io import BytesIO

from ..data_types import STRING, ENTRY_ID, UINT64
from ..data_base_connected import (
    data_base_connected_entry_create, data_base_connected_entry_modify, data_base_connected_save, data_base_connect,
    data_base_create
    
)
from ..structure import EntryStructure
from ..custom_data_types import create_data_type_listing


STRING_LISTING = create_data_type_listing(STRING)


async def test__issue__length_de_sync():
    class TestEntryType(metaclass = EntryStructure):
        id = ENTRY_ID
        system_name = STRING
        flags = UINT64
        
        family_name = STRING
        given_name = STRING
        secondary_name = STRING
        
        auto_complete_names = STRING_LISTING
        
        safe_booru_tags = STRING_LISTING
    
    file_path = '/tmp/test.kdb'
    sync_io = BytesIO()
    
        
    def open_and_write_initial_data_sync_mocked(input_file_path, position, initial_data):
        nonlocal file_path
        nonlocal sync_io
        vampytest.assert_eq(input_file_path, file_path)
        sync_io.seek(position)
        sync_io.write(initial_data)
        sync_io.flush()
        return sync_io
    
    mocked_create = vampytest.mock_globals(
        data_base_create,
        _open_and_write_initial_data_sync = open_and_write_initial_data_sync_mocked,
    )
    
    def open_sync_patched(input_file_path):
        nonlocal file_path
        nonlocal sync_io
        vampytest.assert_eq(input_file_path, file_path)
        sync_io.seek(0)
        return sync_io
    
    mocked_connect = vampytest.mock_globals(
        data_base_connect,
        _open_sync = open_sync_patched,
    )
    
    data_base_connected = await mocked_create(file_path, TestEntryType, 0)
    
    data_base_connected_entry_create(
        data_base_connected,
        (
            ('system_name', 'fujiwara_no_mokou'),
            ('flags', 0),
            ('family_name', 'Fujiwara'),
            ('given_name', 'Mokou'),
            ('secondary_name', 'no'),
            ('auto_complete_names', ('Fujiwara no Mokou', 'Mokou', '藤原 妹紅')),
            ('safe_booru_tags', ('fujiwara_no_mokou',)),
        ),
    )
    data_base_connected_entry_create(
        data_base_connected,
        (
            ('system_name', 'futatsuiwa_mamizou'),
            ('flags', 0),
            ('family_name', 'Futatsuiwa'),
            ('given_name', 'Mamizou'),
            ('secondary_name', None),
            ('auto_complete_names', ('Futatsuiwa Mamizou', 'Mamizou', 'Mamizou Futatsuiwa', '二ッ岩 マミゾウ')),
            ('safe_booru_tags', ('futatsuiwa_mamizou',)),
        ),
    )
    data_base_connected_entry_create(
        data_base_connected,
        (
            ('system_name', 'kaenbyou_rin'),
            ('flags', 0),
            ('family_name', 'Kaenbyou'),
            ('given_name', 'Rin'),
            ('secondary_name', None),
            ('auto_complete_names', ('Kaenbyou Rin', 'Orin', 'Rin', 'Rin Kaenbyou', '火焔猫 燐')),
            ('safe_booru_tags', ('kaenbyou_rin',)),
        ),
    )
    
    await data_base_connected_save(data_base_connected)
    
    data_base_connected = await mocked_connect(file_path, TestEntryType, 0)
    
    data_base_connected_entry_modify(
        data_base_connected,
        data_base_connected.entries[1],
        (
            ('secondary_name', None),
            ('flags', 1),
        ),
    )
    await data_base_connected_save(data_base_connected)
    
    data_base_connected_entry_modify(
        data_base_connected,
        data_base_connected.entries[3],
        (
            ('auto_complete_names', ('Kaenbyou Rin', 'Orin', 'Rin', 'Rin Kaenbyou', '火焔猫 燐', '燐')),
        ),
    )
    await data_base_connected_save(data_base_connected)
    
    data_base_connected = await mocked_connect(file_path, TestEntryType, 0)
    # If no error has been raised we are good.
    # Note, that the issue was is that sometimes python converted UTF-32 to 3 bytes instead of 4
