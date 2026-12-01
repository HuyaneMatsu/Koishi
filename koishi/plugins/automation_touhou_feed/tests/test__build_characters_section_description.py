import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...touhou_core_imaging import TouhouHandlerKey

from ..commands_core import build_characters_section_description
from ..constants import STYLE_BLUE, STYLE_GREEN, STYLE_RED, STYLE_RESET


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    satori = get_touhou_character_by_system_name('komeiji_satori')
    
    yield (
        None,
        (
            f'```ansi\n'
            f'{STYLE_RESET}{STYLE_RED}'
            f'unknown\n'
            f'```'
        ),
    )
    
    yield (
        (
            TouhouHandlerKey(solo = False),
        ),
        (
            f'```ansi\n'
            f'{STYLE_RESET}{STYLE_BLUE}'
            f'*all*\n'
            f'```'
        ),
    )
    
    yield (
        (
            TouhouHandlerKey(solo = True),
        ),
        (
            f'```ansi\n'
            f'{STYLE_RESET}{STYLE_BLUE}'
            f'*all* (solo)\n'
            f'```'
        ),
    )
    
    yield (
        (
            TouhouHandlerKey(koishi, solo = False),
            TouhouHandlerKey(koishi, solo = True),
            TouhouHandlerKey(koishi, satori),
        ),
        (
            f'```ansi\n'
            f'{STYLE_RESET}{STYLE_GREEN}'
            f'Komeiji Koishi\n'
            f'Komeiji Koishi (solo)\n'
            f'Komeiji Koishi + Komeiji Satori\n'
            f'```'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_characters_section_description(handler_keys):
    """
    Tests whether ``build_characters_section_description`` works as intended.
    
    Parameters
    ----------
    handler_keys : `tuple<TouhouHandlerKey>`
        The handler keys to render.
    
    Returns
    -------
    output : `str`
    """
    output = build_characters_section_description(handler_keys)
    vampytest.assert_instance(output, str)
    return output
