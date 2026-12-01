import vampytest

from ..population import hook_populate_by

from .helpers import touhou_character_create


def test__hook_populate_by():
    touhou_character = touhou_character_create(
        6,
        'nyan',
        1,
        'Komeiji',
        'Koishi',
        'Pebble',
        (
            'mindless',
            'steam',
        ),
        (
            'Stone',
            'Rock',
        ),
    )
    
    safe_booru_tag_to_touhou_characters = {}
    touhou_character_lookup = {}
    touhou_character_names = []
    touhou_character_by_system_name_cache = {}
    
    mocked = vampytest.mock_globals(
        hook_populate_by,
        SAFEBOORU_TAG_TO_TOUHOU_CHARACTER = safe_booru_tag_to_touhou_characters,
        TOUHOU_CHARACTER_LOOKUP = touhou_character_lookup,
        TOUHOU_CHARACTER_NAMES = touhou_character_names,
        TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE = touhou_character_by_system_name_cache,
    )
    
    mocked(touhou_character)
    
    vampytest.assert_eq(
        safe_booru_tag_to_touhou_characters,
        {
            'Stone': touhou_character,
            'Rock': touhou_character,
        },
    )
    
    vampytest.assert_eq(
        touhou_character_lookup,
        {
            'mindless': touhou_character,
            'steam': touhou_character,
        },
    )
    
    vampytest.assert_eq(
        touhou_character_names,
        [
            'mindless',
            'steam',
        ],
    )
    
    vampytest.assert_eq(
        touhou_character_by_system_name_cache,
        {},
    )
    
