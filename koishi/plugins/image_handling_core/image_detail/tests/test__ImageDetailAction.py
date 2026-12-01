import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..action import ImageDetailAction


def _assert_fields_set(image_detail_action):
    """
    Asserts whether every fields are set of the given image detail tag.
    
    Parameters
    ----------
    image_detail_action : ``ImageDetailAction``
        Image detail tag to test.
    """
    vampytest.assert_instance(image_detail_action, ImageDetailAction)
    vampytest.assert_instance(image_detail_action.tag, str)
    vampytest.assert_instance(image_detail_action.source, int)
    vampytest.assert_instance(image_detail_action.target, int)


def test__ImageDetailAction__new():
    """
    Tests whether ``ImageDetailAction.__new__`` works as intended.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    tag = 'kiss'
    source = ran_id
    target = yukari_id
    
    image_detail_action = ImageDetailAction(tag, source, target)
    _assert_fields_set(image_detail_action)
    
    vampytest.assert_eq(image_detail_action.tag, tag)
    vampytest.assert_is(image_detail_action.source, source)
    vampytest.assert_is(image_detail_action.target, target)


def test__ImageDetailAction__unpack():
    """
    Tests whether ``ImageDetailAction`` unpacking works as intended.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    tag = 'kiss'
    source = ran_id
    target = yukari_id
    
    image_detail_action = ImageDetailAction(tag, source, target)
    
    output = [*image_detail_action]
    vampytest.assert_eq(len(output), len(image_detail_action))


def _iter_options__iter_characters():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            ran_id,
            yukari_id,
        },
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': 0,
        },
        {
            ran_id,
        },
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': 0,
            'target': yukari_id,
        },
        {
            yukari_id,
        },
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': 0,
            'target': 0,
        },
        set(),
    )


@vampytest._(vampytest.call_from(_iter_options__iter_characters()).returning_last())
def test__ImageDetailAction__iter_characters(keyword_parameters):
    """
    Tests whether ``ImageDetailAction.iter_characters`` works as intended.
    
    Parameters
    ----------
    keyword_parameters : `dict<str, object>`
        Keyword parameters to create instance with.
    
    Returns
    -------
    output : `set<int>`
    """
    image_detail_action = ImageDetailAction(**keyword_parameters)
    
    output = {*image_detail_action.iter_characters()}
    
    for element in output:
        vampytest.assert_instance(element, int)
    
    return output


def _iter_options__gt__same_type():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        False,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'lick',
            'source': ran_id,
            'target': yukari_id,
        },
        False,
    )
    
    yield (
        {
            'tag': 'lick',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        True,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': yukari_id,
            'target': yukari_id,
        },
        False,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': yukari_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': ran_id,
        },
        True,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': 0,
            'target': yukari_id,
        },
        True,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': 0,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        False,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': 0,
        },
        True,
    )
    
    yield (
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': 0,
        },
        {
            'tag': 'kiss',
            'source': ran_id,
            'target': yukari_id,
        },
        False,
    )


@vampytest._(vampytest.call_from(_iter_options__gt__same_type()).returning_last())
def test__ImageDetailAction__gt__same_type(keyword_parameters_0, keyword_parameters_1):
    """
    Tests whether ``ImageDetailAction.__gt__`` works as intended.
    
    Case: same type.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    keyword_parameters_1 : `dict<str, object>`
        Keyword parameters to create instance with.
    
    Returns
    -------
    output : `bool`
    """
    image_detail_action_0 = ImageDetailAction(**keyword_parameters_0)
    image_detail_action_1 = ImageDetailAction(**keyword_parameters_1)
    
    output = image_detail_action_0 > image_detail_action_1
    vampytest.assert_instance(output, bool)
    return output
