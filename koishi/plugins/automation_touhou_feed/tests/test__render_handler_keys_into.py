import vampytest
 
from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...touhou_core_imaging import TouhouHandlerKey

from ..commands_core import render_handler_keys_into
from ..constants import STYLE_BLUE, STYLE_GREEN


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    satori = get_touhou_character_by_system_name('komeiji_satori')
    
    yield (
        (
            TouhouHandlerKey(koishi, solo = False),
            TouhouHandlerKey(koishi, solo = True),
            TouhouHandlerKey(koishi, satori),
        ),
        990,
        (
            f'{STYLE_GREEN}'
            f'Komeiji Koishi\n'
            f'Komeiji Koishi (solo)\n'
            f'Komeiji Koishi + Komeiji Satori'
        ),
    )
    
    yield (
        (
            TouhouHandlerKey(koishi, solo = False),
            TouhouHandlerKey(koishi, solo = True),
            TouhouHandlerKey(koishi, satori),
        ),
        50,
        (
            f'{STYLE_GREEN}'
            f'Komeiji Koishi\n'
            f'Komeiji Koishi (solo)\n'
            f'{STYLE_BLUE}'
            f'... + 1'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__render_handler_keys_into(handler_keys, truncate_after):
    """
    Tests whether ``render_handler_keys_into`` works as intended.
    
    Parameters
    ----------
    handler_keys : `tuple<TouhouHandlerKey>`
        The handler keys to render.
    
    truncate_after : `int`
        The amount of characters to truncate after.
    
    Returns
    -------
    output : `str`
    """
    into = render_handler_keys_into([], handler_keys, truncate_after)
    vampytest.assert_instance(into, list)
    for element in into:
        vampytest.assert_instance(element, str)
    return ''.join(into)
