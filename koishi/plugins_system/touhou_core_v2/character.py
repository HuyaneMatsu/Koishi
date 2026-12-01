__all__ = (
    'TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP',
    'TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE', 'TOUHOU_CHARACTER_DATA_BASE', 'TouhouCharacter'
)


from os.path import dirname as get_parent_directory_path, join as join_paths
from scarletio import get_event_loop

from ...koakuma_db_v0 import EntryStructure, STRING, create_data_type_listing, ENTRY_ID, data_base_create_or_connect, UINT64

from .population import hook_populate_by


TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP = 0
TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE = 1


STRING_LISTING = create_data_type_listing(STRING)


class TouhouCharacter(metaclass = EntryStructure):
    id = ENTRY_ID
    system_name = STRING
    flags = UINT64
    
    family_name = STRING
    given_name = STRING
    secondary_name = STRING
    
    auto_complete_names = STRING_LISTING
    
    safe_booru_tags = STRING_LISTING


TOUHOU_CHARACTER_DATA_BASE = get_event_loop().run(data_base_create_or_connect(
    join_paths(get_parent_directory_path(__file__), 'TOUHOU_CHARACTER_DATABASE.kdb'),
    TouhouCharacter,
    0,
))


for touhou_character in TOUHOU_CHARACTER_DATA_BASE.entries.values():
    hook_populate_by(touhou_character)
