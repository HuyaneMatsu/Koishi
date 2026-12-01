import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import _produce_single_action


def _iter_options():
    chen = get_touhou_character_by_system_name('chen')
    ran = get_touhou_character_by_system_name('yakumo_ran')
    yukari = get_touhou_character_by_system_name('yakumo_yukari')
    
    yield (
        'kiss',
        None,
        None,
        (
            '.with_action(\n'
            '    ACTION_TAG_KISS, 0, 0,\n'
            ')'
        ),
    )
    
    yield (
        'kiss',
        chen,
        None,
        (
            '.with_action(\n'
            '    ACTION_TAG_KISS, chen_id, 0,\n'
            ')'
        ),
    )
    
    yield (
        'kiss',
        None,
        chen,
        (
            '.with_action(\n'
            '    ACTION_TAG_KISS, 0, chen_id,\n'
            ')'
        ),
    )
    
    yield (
        'kiss',
        ran,
        yukari,
        (
            '.with_action(\n'
            '    ACTION_TAG_KISS, yakumo_ran_id, yakumo_yukari_id,\n'
            ')'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_single_action(action_tag, source_character, target_character):
    """
    Tests whether ``_produce_single_action`` works as intended.
    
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
    output = [*_produce_single_action(action_tag, source_character, target_character)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
