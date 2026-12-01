import vampytest

from ..matching import get_touhou_character_names_like


def _iter_options():
    yield (
        'Komeiji Koishi',
        [
            'Komeiji Koishi',
        ],
    )
    
    yield (
        'aya',
        [
            'Aya',
            'Ayana',
            'Layla',
            'Ariya',
            'Haniyasushin Keiki', 
            'Kagiyama Hina',
            'Kaguya',
            'Ran Yakumo',
            'Sakuya',
            'Yukari Yakumo',
            'Kurodani Yamame',
            'Yoshika Miyako',
            'Kanako Yasaka',
            'Narumi Yatadera',
            'Takane Yamashiro',
            'Sannyo Komakusa',
            'Suwako Moriya',
            'Tenkajin Chiyari',
            'Asama Yuiman',
            'Kazami Yuuka',
            'Sanae Kochiya',
            'Sukuna Shinmyoumaru',
        ],
    )
    
    yield (
        'oguu',
        [
            'Joutouguu Mayumi',
            'Hoshiguma Yuugi',
        ],
    )
    
    yield (
        'Gilgamesh',
        [],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_touhou_character_names_like(value):
    return get_touhou_character_names_like(value)
