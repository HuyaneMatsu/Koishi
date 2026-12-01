import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import producer_default


def _iter_options():
    chen = get_touhou_character_by_system_name('chen')
    ran = get_touhou_character_by_system_name('yakumo_ran')
    
    yield (
        None,
        None,
        None,
        None,
        'https://orindance.party/miau',
        (
            '# TODO\n'
            'TOUHOU_ACTION_ALL.add(\n'
            '    \'https://orindance.party/miau\',\n'
            ')\n'
            '\n'
        ),
    )
    
    yield (
        {chen, ran},
        {'hug', 'kiss'},
        {'hey', 'mister'},
        'sister',
        'https://orindance.party/miau',
        (
            '# TODO hey mister\n'
            'TOUHOU_ACTION_ALL.add(\n'
            '    \'https://orindance.party/miau\',\n'
            ').with_actions(\n'
            '    (ACTION_TAG_HUG, 0, 0),\n'
            '    (ACTION_TAG_KISS, 0, 0),\n'
            ').with_characters(\n'
            '    chen_id,\n'
            '    yakumo_ran_id,\n'
            ').with_creator(\n'
            '    \'sister\',\n'
            ')\n'
            '\n'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__producer_default(characters, action_tags, unidentified, creator, url):
    """
    Tests whether ``producer_default`` works as intended.
    
    Parameters
    ----------
    characters : `None | set<TouhouCharacter>`
        Touhou characters.
    
    action_tags : `None | set<str>`
        Action tags.
    
    unidentified : `None | set<str>`
        Unidentified name parts.
    
    creator : `None | str`
        The image's creator.
    
    url : `str`
        Url to the image.
    
    Returns
    -------
    output : `str`
    """
    output = [*producer_default(characters, action_tags, unidentified, creator, url)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
