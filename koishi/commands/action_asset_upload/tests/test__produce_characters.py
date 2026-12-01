import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import _produce_characters


def _iter_options():
    chen = get_touhou_character_by_system_name('chen')
    ran = get_touhou_character_by_system_name('yakumo_ran')
    yukari = get_touhou_character_by_system_name('yakumo_yukari')
    
    yield (
        {chen},
        (
            '.with_character(\n'
            '    chen_id,\n'
            ')'
        ),
    )
    
    yield (
        {yukari, ran},
        (
            '.with_characters(\n'
            '    yakumo_ran_id,\n'
            '    yakumo_yukari_id,\n'
            ')'
        ),
    )
    
    yield (
        None,
        (
            ''
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_characters(characters):
    """
    Tests whether ``_produce_characters`` works as intended.
    
    Parameters
    ----------
    characters : `None | set<TouhouCharacter>`
        The characters to render.
    
    Returns
    -------
    output : `str`
    """
    output = [*_produce_characters(characters)]
    
    for element in output:
        vampytest.assert_instance(element, str)
        
    return ''.join(output)
