import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..rendering import is_cross_target


def _iter_options():
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    
    yield (
        None,
        None,
        None,
        False,
    )
    
    yield (
        {chen_id, ran_id},
        {'handhold', 'kiss'},
        None,
        False,
    )
    
    yield (
        {chen_id, ran_id},
        {'handhold'},
        {'hey'},
        False,
    )
    
    yield (
        {chen_id, ran_id},
        {'kiss'},
        None,
        False,
    )
    
    for tag in ('handhold',):
        yield (
            {chen_id, ran_id},
            {tag},
            None,
            True,
        )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__is_cross_target(characters, action_tags, unidentified):
    """
    Tests whether ``is_cross_target`` works as intended.
    
    Parameters
    ----------
    characters : `None | set<TouhouCharacter>`
        Touhou characters.
    
    action_tags : `None | set<str>`
        Action tags.
    
    unidentified : `None | set<str>`
        Unidentified name parts.
    
    Returns
    -------
    output : `bool`
    """
    output = is_cross_target(characters, action_tags, unidentified)
    vampytest.assert_instance(output, bool)
    return output
