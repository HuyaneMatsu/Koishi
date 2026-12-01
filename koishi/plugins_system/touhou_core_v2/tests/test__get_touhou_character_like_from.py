import vampytest

from ..matching import get_touhou_character_like_from
from ..utils import get_touhou_character_by_system_name


def _iter_options():
    yield (
        'Komeiji Koishi',
        [
            get_touhou_character_by_system_name('komeiji_koishi'),
        ],
        get_touhou_character_by_system_name('komeiji_koishi'),
    )
    
    yield (
        'Komeiji Koishi',
        [
            get_touhou_character_by_system_name('shameimaru_aya'),
            get_touhou_character_by_system_name('reiuji_utsuho'),
        ],
        None,
    )
    
    yield (
        'aya',
        [
            get_touhou_character_by_system_name('shameimaru_aya'),
            get_touhou_character_by_system_name('reiuji_utsuho'),
        ],
        get_touhou_character_by_system_name('shameimaru_aya'),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_touhou_character_like_from(value, characters):
    return get_touhou_character_like_from(value, characters)
