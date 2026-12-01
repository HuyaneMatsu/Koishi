import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..action_filtering import PARAMETER_WILD_CARD, get_character_suggestions


def _iter_options():
    orin_id = get_touhou_character_by_system_name('kaenbyou_rin').id
    okuu_id = get_touhou_character_by_system_name('reiuji_utsuho').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    
    yield (
        [],
        False,
        None,
        None,
    )
    
    yield (
        [],
        True,
        None,
        [
            PARAMETER_WILD_CARD,
        ],
    )
    
    yield (
        [
            orin_id,
            okuu_id,
            ran_id,
        ],
        False,
        None,
        [
            PARAMETER_WILD_CARD,
            'Kaenbyou Rin',
            'Reiuji Utsuho',
            'Yakumo Ran',
        ],
    )
    
    yield (
        [],
        False,
        'ki',
        None,
    )
    
    yield (
        [
            orin_id,
            okuu_id,
            ran_id,
        ],
        False,
        'rin',
        [
            'rin',
            'ran',
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_character_suggestions(touhou_character_ids, allow_wild_card, input_value):
    """
    Tests whether ``get_character_suggestions`` works as intended.
    
    Parameters
    ----------
    touhou_character_ids : `set<int>`
        Characters to auto complete from.
    allow_wild_card : `bool`
        Whether wild card option is allowed.
    input_value : `None`, `str`
        Characters to auto complete from.
    
    Returns
    -------
    output : `None | list<str>`
    """
    output = get_character_suggestions(touhou_character_ids, allow_wild_card, input_value)
    vampytest.assert_instance(output, list, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, str)
    return output
