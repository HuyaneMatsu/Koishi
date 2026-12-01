import vampytest

from ..character import TouhouCharacter
from ..tags import parse_touhou_characters_from_tags
from ..utils import get_touhou_character_by_system_name


def _iter_options():
    yield (
        None,
        set(),
    )
    
    yield (
        frozenset(('aya', 'sitting'),),
        set(),
    )
    
    yield (
        frozenset(('komeiji_koishi', 'komeiji_satori'),),
        {
            get_touhou_character_by_system_name('komeiji_koishi'),
            get_touhou_character_by_system_name('komeiji_satori'),
        },
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__parse_touhou_characters_from_tags(tags):
    output = parse_touhou_characters_from_tags(tags)
    vampytest.assert_instance(output, set)
    for element in output:
        vampytest.assert_instance(element, TouhouCharacter)
    return output
