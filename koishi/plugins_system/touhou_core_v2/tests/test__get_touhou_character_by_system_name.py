import vampytest

from ..character import TouhouCharacter
from ..utils import get_touhou_character_by_system_name


def _iter_options__passing():
    yield 'komeiji_koishi'
    yield 'komeiji_satori'


def _iter_options__raising():
    yield 'koishi'
    yield 'satori'


@vampytest._(vampytest.call_from(_iter_options__passing()))
@vampytest._(vampytest.call_from(_iter_options__raising()).raising(RuntimeError))
def test__get_touhou_character_by_system_name(system_name):
    output = get_touhou_character_by_system_name(system_name)
    vampytest.assert_instance(output, TouhouCharacter)
    return output
