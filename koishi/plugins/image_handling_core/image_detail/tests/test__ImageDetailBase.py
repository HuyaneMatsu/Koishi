import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..action import ImageDetailAction
from ..base import ImageDetailBase


URL = 'https://www.orindance.party/'


def _assert_fields_set(image_detail):
    """
    Asserts whether every fields of the image detail are set.
    
    Parameters
    ----------
    image_detail : ``ImageDetailBase``
        The image detail to test.
    """
    vampytest.assert_instance(image_detail, ImageDetailBase)
    vampytest.assert_instance(image_detail.url, str)


def test__ImageDetailBase__new():
    """
    Tests whether ``ImageDetailBase.__new__`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    _assert_fields_set(image_detail)
    vampytest.assert_eq(image_detail.url, URL)


def test__ImageDetailBase__provider():
    """
    Tests whether ``ImageDetailBase.provider`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    vampytest.assert_eq(image_detail.provider, None)


def test__ImageDetailBase__with_provider():
    """
    Tests whether ``ImageDetailBase.with_provider`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_provider('hey mister')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.provider, None)


def test__ImageDetailBase__tags():
    """
    Tests whether ``ImageDetailBase.tags`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    vampytest.assert_eq(image_detail.tags, None)


def test__ImageDetailBase__with_tags():
    """
    Tests whether ``ImageDetailBase.with_tags`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_tags(frozenset(('hey', 'mister')))
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.tags, None)


def test__ImageDetailBase__repr():
    """
    Tests whether ``ImageDetailBase.__repr__`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    output = repr(image_detail)
    vampytest.assert_instance(output, str)


def test__ImageDetailBase__hash():
    """
    Tests whether ``ImageDetailBase.__hash__`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    output = hash(image_detail)
    vampytest.assert_instance(output, int)


def _iter_options__eq__same_type():
    url_0 = 'https://www.orindance.party/'
    url_1 = 'https://www.orindance.party/?ehy=mister'
    
    yield url_0, url_0, True
    yield url_0, url_1, False


@vampytest._(vampytest.call_from(_iter_options__eq__same_type()).returning_last())
def test__ImageDetailBase__eq__same_type(url_0, url_1):
    """
    Tests whether ``ImageDetailBase.__eq__`` works as intended.
    
    Case: Same type.
    
    Parameters
    ----------
    url_0 : `str`
        Url to create instance with.
    url_1 : `str`
        Url to create instance with.
    
    Returns
    -------
    output : `bool`
    """
    image_detail_0 = ImageDetailBase(url_0)
    image_detail_1 = ImageDetailBase(url_1)
    
    output = image_detail_0 == image_detail_1
    vampytest.assert_instance(output, bool)
    return output


def test__ImageDetailBase__eq__different_type():
    """
    Tests whether ``ImageDetailBase.__eq__`` works as intended.
    
    Case: Different type.
    """
    image_detail = ImageDetailBase(URL)
    
    output = image_detail == object()
    vampytest.assert_instance(output, bool)
    vampytest.assert_eq(output, False)


def test__ImageDetailBase__characters():
    """
    Tests whether ``ImageDetailBase.characters`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_character__none():
    """
    Tests whether ``ImageDetailBase.with_character`` works as intended.
    
    Case: no characters yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_character__with_character():
    """
    Tests whether ``ImageDetailBase.with_character`` works as intended.
    
    Case: with characters.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_character(yukari_id)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_character__with_overlapping_characters():
    """
    Tests whether ``ImageDetailBase.with_character`` works as intended.
    
    Case: with overlapping characters.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_character(ran_id)
    image_detail.with_character(yukari_id)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_characters__none():
    """
    Tests whether ``ImageDetailBase.with_characters`` works as intended.
    
    Case: no characters yet.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_characters(chen_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_characters__with_character():
    """
    Tests whether ``ImageDetailBase.with_characters`` works as intended.
    
    Case: with character.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_character(yukari_id)
    output = image_detail.with_characters(chen_id, ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_characters__with_overlapping_characters():
    """
    Tests whether ``ImageDetailBase.with_characters`` works as intended.
    
    Case: with overlapping characters.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_character(ran_id)
    image_detail.with_character(yukari_id)
    output = image_detail.with_characters(chen_id, ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_action__none():
    """
    Tests whether ``ImageDetailBase.with_action`` works as intended.
    
    Case: No actions yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_action__tuple():
    """
    Tests whether ``ImageDetailBase.with_action`` works as intended.
    
    Case: Using tuple.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_action__with_action():
    """
    Tests whether ``ImageDetailBase.with_action`` works as intended.
    
    Case: with actions.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_action('lick', ran_id, yukari_id)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_action__with_overlapping_actions():
    """
    Tests whether ``ImageDetailBase.with_action`` works as intended.
    
    Case: with overlapping actions.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_action('kiss', ran_id, yukari_id)
    image_detail.with_action('lick', ran_id, yukari_id)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_actions__none():
    """
    Tests whether ``ImageDetailBase.with_actions`` works as intended.
    
    Case: no actions yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_actions__tuple():
    """
    Tests whether ``ImageDetailBase.with_actions`` works as intended.
    
    Case: using tuple.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_actions(
        ('kiss', ran_id, yukari_id),
        ('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_actions__with_action():
    """
    Tests whether ``ImageDetailBase.with_actions`` works as intended.
    
    Case: with action.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_action('fluff', chen_id, yukari_id)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__with_actions__with_overlapping_actions():
    """
    Tests whether ``ImageDetailBase.with_actions`` works as intended.
    
    Case: with overlapping actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_action('kiss', ran_id, yukari_id)
    image_detail.with_action('fluff', chen_id, yukari_id)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.actions, None)
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailBase__creators():
    """
    Tests whether ``ImageDetailBase.creators`` works as intended.
    """
    image_detail = ImageDetailBase(URL)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creator__none():
    """
    Tests whether ``ImageDetailBase.with_creator`` works as intended.
    
    Case: no creators yet.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creator__with_creator():
    """
    Tests whether ``ImageDetailBase.with_creator`` works as intended.
    
    Case: with creators.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_creator('lord')
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creator__with_overlapping_creators():
    """
    Tests whether ``ImageDetailBase.with_creator`` works as intended.
    
    Case: with overlapping creators.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_creator('pudding')
    image_detail.with_creator('lord')
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creators__none():
    """
    Tests whether ``ImageDetailBase.with_creators`` works as intended.
    
    Case: no creators yet.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_creators('frog', 'lord')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creators__with_creator():
    """
    Tests whether ``ImageDetailBase.with_creators`` works as intended.
    
    Case: with creator.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_creator('lord')
    output = image_detail.with_creators('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__with_creators__with_overlapping_creators():
    """
    Tests whether ``ImageDetailBase.with_creators`` works as intended.
    
    Case: with overlapping creators.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_creator('pudding')
    image_detail.with_creator('lord')
    output = image_detail.with_creators('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailBase__editors():
    """
    Tests whether ``ImageDetailBase.editors`` works as intended.
    """
    
    image_detail = ImageDetailBase(URL)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editor__none():
    """
    Tests whether ``ImageDetailBase.with_editor`` works as intended.
    
    Case: no editors yet.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editor__with_editor():
    """
    Tests whether ``ImageDetailBase.with_editor`` works as intended.
    
    Case: with editors.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_editor('lord')
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editor__with_overlapping_editors():
    """
    Tests whether ``ImageDetailBase.with_editor`` works as intended.
    
    Case: with overlapping editors.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_editor('pudding')
    image_detail.with_editor('lord')
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editors__none():
    """
    Tests whether ``ImageDetailBase.with_editors`` works as intended.
    
    Case: no editors yet.
    """
    image_detail = ImageDetailBase(URL)
    output = image_detail.with_editors('frog', 'lord')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editors__with_editor():
    """
    Tests whether ``ImageDetailBase.with_editors`` works as intended.
    
    Case: with editor.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_editor('lord')
    output = image_detail.with_editors('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailBase__with_editors__with_overlapping_editors():
    """
    Tests whether ``ImageDetailBase.with_editors`` works as intended.
    
    Case: with overlapping editors.
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_editor('pudding')
    image_detail.with_editor('lord')
    output = image_detail.with_editors('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, None)


def _iter_options__iter_actions():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    yield (
        [],
        [],
    )
    
    yield (
        [
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ],
        [],
    )


@vampytest._(vampytest.call_from(_iter_options__iter_actions()).returning_last())
def test__ImageDetailBase__iter_actions(actions):
    """
    Tests whether ``ImageDetailBase.iter_actions`` works as intended.
    
    Parameters
    ----------
    actions : `list<ImageDetailAction>`
        Actions to create the image detail with.
    
    Returns
    -------
    output : `list<ImageDetailAction>`
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_actions(*actions)
    
    return [*image_detail.iter_actions()]


def _iter_options__has_action_tag():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    yield (
        [],
        'lick',
        False
    )
    
    yield (
        [
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ],
        'lick',
        False,
    )
    
    yield (
        [
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ],
        'hug',
        False,
    )


@vampytest._(vampytest.call_from(_iter_options__has_action_tag()).returning_last())
def test__ImageDetailBase__has_action_tag(actions, action_tag):
    """
    Tests whether ``ImageDetailBase.has_action_tag`` works as intended.
    
    Parameters
    ----------
    actions : `list<ImageDetailAction>`
        Actions to create the image detail with.
    action_tag : `str`
        Action tag to check for.
    
    Returns
    -------
    output : `list<ImageDetailAction>`
    """
    image_detail = ImageDetailBase(URL)
    image_detail.with_actions(*actions)
    
    output = image_detail.has_action_tag(action_tag)
    vampytest.assert_instance(output, bool)
    return output


def test__ImageDetailBase__copy():
    """
    Tests whether ``ImageDetailBase.copy`` works as intended.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_provider('mister')
    image_detail.with_tags(frozenset(('its', 'sister')))
    image_detail.with_characters(chen_id, ran_id)
    image_detail.with_actions(
        ImageDetailAction('hug', chen_id, yukari_id),
        ImageDetailAction('kiss', chen_id, yukari_id),
    )
    image_detail.with_creators('hey', 'sister')
    image_detail.with_editors('to', 'be')
    
    
    copy = image_detail.copy()
    _assert_fields_set(copy)
    vampytest.assert_is_not(image_detail, copy)
    
    vampytest.assert_eq(copy.url, image_detail.url)
    vampytest.assert_eq(copy.provider, image_detail.provider)
    vampytest.assert_eq(copy.tags, image_detail.tags)
    vampytest.assert_eq(copy.characters, image_detail.characters)
    vampytest.assert_eq(copy.actions, image_detail.actions)
    vampytest.assert_eq(copy.creators, image_detail.creators)
    vampytest.assert_eq(copy.editors, image_detail.editors)


def test__ImageDetailBase__create_action_subset__no_matching_actions():
    """
    Tests whether ``ImageDetailBase.create_action_subset`` works as intended.
    
    Case: No matching actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_actions(
        ImageDetailAction('hug', chen_id, yukari_id),
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
    )
    
    subset = image_detail.create_action_subset('lick')
    vampytest.assert_is(subset, None)


def test__ImageDetailBase__create_action_subset__matching_actions():
    """
    Tests whether ``ImageDetailBase.create_action_subset`` works as intended.
    
    Case: Matching actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailBase(URL)
    image_detail.with_actions(
        ImageDetailAction('hug', chen_id, yukari_id),
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
    )
    
    subset = image_detail.create_action_subset('kiss')
    vampytest.assert_is(subset, None)


def _iter_options__name():
    yield 'https://www.orindance.party/', ''
    yield 'https://www.orindance.party/koishi.png', 'koishi'
    yield 'https://www.orindance.party/koishi-pocky-0000.png', 'koishi-pocky-0000'


@vampytest._(vampytest.call_from(_iter_options__name()).returning_last())
def test__ImageDetailBase__name(url):
    """
    Tests whether ``ImageDetailBase.name`` works as intended.
    
    Parameters
    ----------
    url : `str`
        Url to create the image detail with.
    
    Returns
    -------
    output : `list<ImageDetailAction>`
    """
    image_detail = ImageDetailBase(url)
    
    output = image_detail.name
    vampytest.assert_instance(output, str)
    return output
