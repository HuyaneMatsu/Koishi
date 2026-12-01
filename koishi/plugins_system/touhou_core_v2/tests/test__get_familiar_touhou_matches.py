import vampytest

from ..matching import get_familiar_touhou_matches
from ..utils import get_touhou_character_by_system_name


def _iter_options():
    yield (
        'Komeiji Koishi',
        [
            (get_touhou_character_by_system_name('komeiji_koishi'), 'Komeiji Koishi'),
        ],
    )
    
    yield (
        'aya',
        [
            (get_touhou_character_by_system_name('prismriver_layla'), 'Layla'),
            (get_touhou_character_by_system_name('izayoi_sakuya'), 'Sakuya'),
            (get_touhou_character_by_system_name('houraisan_kaguya'), 'Kaguya'),
            (get_touhou_character_by_system_name('shameimaru_aya'), 'Aya'),
        ],
    )
    
    yield (
        'okuu',
        [
            (get_touhou_character_by_system_name('reiuji_utsuho'), 'Okuu'),
        ],
    )
    
    yield (
        'Gilgamesh',
        [],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_familiar_touhou_matches(value):
    return get_familiar_touhou_matches(value)
