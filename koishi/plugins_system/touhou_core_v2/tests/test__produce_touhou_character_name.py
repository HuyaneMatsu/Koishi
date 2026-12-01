import vampytest

from ..character import (
    TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP, TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE
)
from ..utils import produce_touhou_character_name

from .helpers import touhou_character_create


def _iter_options():
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            None,
            None,
            None,
            None,
            None,
        ),
        'Unknown',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            'Komeiji',
            None,
            None,
            None,
            None,
        ),
        'Komeiji',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            'Komeiji',
            'Koishi',
            None,
            None,
            None,
        ),
        'Komeiji Koishi',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            None,
            'Koishi',
            None,
            None,
            None,
        ),
        'Koishi',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            None,
            None,
            'Pebble',
            None,
            None,
        ),
        'Pebble',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            0,
            'Komeiji',
            'Koishi',
            'Pebble',
            None,
            None,
        ),
        'Komeiji Koishi Pebble',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            (1 << TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE),
            'Komeiji',
            'Koishi',
            'Pebble',
            None,
            None,
        ),
        'Komeiji Pebble Koishi',
    )
    
    yield (
        touhou_character_create(
            5,
            'nyan',
            (1 << TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP),
            'Komeiji',
            'Koishi',
            None,
            None,
            None,
        ),
        'Komeiji no Koishi',
    )
    


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_touhou_character_name(touhou_character):
    parts = [*produce_touhou_character_name(touhou_character)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
