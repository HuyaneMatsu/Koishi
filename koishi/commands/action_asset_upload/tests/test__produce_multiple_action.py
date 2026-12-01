import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import _produce_multiple_action


def _iter_options():
    ran = get_touhou_character_by_system_name('yakumo_ran')
    yukari = get_touhou_character_by_system_name('yakumo_yukari')
    
    yield (
        (
            (
                'kiss',
                None,
                None,
            ),
            (
                'kiss',
                ran,
                yukari,
            ),
        ),
        (
            '.with_actions(\n'
            '    (ACTION_TAG_KISS, 0, 0),\n'
            '    (ACTION_TAG_KISS, yakumo_ran_id, yakumo_yukari_id),\n'
            ')'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_multiple_action(items):
    """
    Tests whether ``_produce_multiple_action`` works as intended.
    
    Parameters
    ----------
    items : `tuple<(str, None | TouhouCharacter, None | TouhouCharacter)>`
        Action items to produce.
    
    Returns
    -------
    output : `str`
    """
    output = [*_produce_multiple_action(*items)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
