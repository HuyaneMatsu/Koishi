import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import _produce_action_internal


def _iter_options():
    chen = get_touhou_character_by_system_name('chen')
    ran = get_touhou_character_by_system_name('yakumo_ran')
    yukari = get_touhou_character_by_system_name('yakumo_yukari')
    
    yield (
        'kiss',
        None,
        None,
        (
            'ACTION_TAG_KISS, 0, 0'
        ),
    )
    
    yield (
        'kiss',
        chen,
        None,
        (
            'ACTION_TAG_KISS, chen_id, 0'
        ),
    )
    
    yield (
        'kiss',
        None,
        chen,
        (
            'ACTION_TAG_KISS, 0, chen_id'
        ),
    )
    
    yield (
        'kiss',
        ran,
        yukari,
        (
            'ACTION_TAG_KISS, yakumo_ran_id, yakumo_yukari_id'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_action_internal(action_tag, source_character, target_character):
    """
    Tests whether ``_produce_action_internal`` works as intended.
    
    Parameters
    ----------
    action_tag : `str`
        The action tag to render.
    
    source_character : `None | TouhouCharacter`
        Source touhou character.
    
    target_character : `None | TouhouCharacter`
        Target touhou character.
    
    Returns
    -------
    output : `str`
    """
    output = [*_produce_action_internal(action_tag, source_character, target_character)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
