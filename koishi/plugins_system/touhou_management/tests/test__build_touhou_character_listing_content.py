import vampytest

from ...touhou_core_v2.tests.helpers import touhou_character_create

from ..listing_building import build_touhou_character_listing_content


def _iter_options():
    touhou_character_0 = touhou_character_create(
        5,
        'nyan',
        0,
        None,
        None,
        None,
        None,
        None,
    )
    
    touhou_character_1 = touhou_character_create(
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
    
    yield (
        [
            touhou_character_0,
            touhou_character_1,
        ],
        (
            'Built name               | Flags                                     | Family name    | Auto-complete names | Safe-booru tags\n'
            'Id                       |                                           | Given name     |                     |\n'
            'System name              |                                           | Secondary name |                     |\n'
            '=========================+===========================================+================+=====================+================\n'
            'Unknown                  |                                           |                |                     |\n'
            '5                        |                                           |                |                     |\n'
            'nyan                     |                                           |                |                     |\n'
            '-------------------------+-------------------------------------------+----------------+---------------------+----------------\n'
            'Komeiji no Koishi Pebble | family name references location ownership | Komeiji        | mindless            | Stone\n'
            '6                        |                                           | Koishi         | steam               | Rock\n'
            'nyan                     |                                           | Pebble         |                     |\n'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_touhou_character_listing_content(touhou_character_listing):
    output = build_touhou_character_listing_content(touhou_character_listing)
    vampytest.assert_instance(output, str)
    return output
