import vampytest

from ..matching import get_touhou_character_like
from ..utils import get_touhou_character_by_system_name


def _iter_options():
    yield (
        'Komeiji Koishi',
        get_touhou_character_by_system_name('komeiji_koishi'),
    )
    
    yield (
        'aya',
        get_touhou_character_by_system_name('shameimaru_aya'),
    )
    
    yield (
        'oguu',
        get_touhou_character_by_system_name('joutouguu_mayumi'),
    )
    
    yield (
        'Gilgamesh',
        None,
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_touhou_character_like(value):
    return get_touhou_character_like(value)
