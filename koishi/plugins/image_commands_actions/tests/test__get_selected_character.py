import vampytest

from ....plugins_system.touhou_core_v2 import TouhouCharacter, get_touhou_character_by_system_name

from ..action_filtering import PARAMETER_WILD_CARD, get_selected_character


def _iter_options():
    koishi = get_touhou_character_by_system_name('komeiji_koishi')
    
    yield None, None
    yield PARAMETER_WILD_CARD, None
    yield PARAMETER_WILD_CARD.upper(), None
    yield 'Komeiji Koishi', koishi
    yield 'KOMEIJI KOISHI', koishi
    yield 'koishi', koishi
    yield 'KOISHI', koishi


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_selected_character(character_name):
    """
    Tests whether ``get_selected_character`` works as intended.
    
    Parameters
    ----------
    character_name : `None | str`
        Character name to get character for.
    
    Returns
    -------
    output : `None | TouhouCharacter`
    """
    output = get_selected_character(character_name)
    vampytest.assert_instance(output, TouhouCharacter, nullable = True)
    return output
