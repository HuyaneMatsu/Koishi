import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import producer_self_target


def _iter_options():
    chen = get_touhou_character_by_system_name('chen')
    
    yield (
        chen,
        'pocky_self',
        'sister',
        'https://orindance.party/miau',
        (
            'TOUHOU_ACTION_ALL.add(\n'
            '    \'https://orindance.party/miau\',\n'
            ').with_action(\n'
            '    ACTION_TAG_POCKY_SELF, chen_id, chen_id,\n'
            ').with_creator(\n'
            '    \'sister\',\n'
            ')\n'
            '\n'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__producer_self_target(source_character, action_tag, creator, url):
    """
    Tests whether ``producer_self_target`` works as intended.
    
    Parameters
    ----------
    source_character : ``TouhouCharacter``
        Source character.
    
    action_tag : `str`
        Action tag.
    
    creator : `None | str`
        The image's creator.
    
    Returns
    -------
    output : `str`
    """
    output = [*producer_self_target({source_character}, {action_tag}, None, creator, url)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
