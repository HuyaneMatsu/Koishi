import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ..action import ImageDetailAction
from ..static import ImageDetailStatic


URL = 'https://www.orindance.party/'
   
    
def _assert_fields_set(image_detail):
    """
    Asserts whether every fields of the image detail are set.
    
    Parameters
    ----------
    image_detail : ``ImageDetailStatic``
        The image detail to test.
    """
    vampytest.assert_instance(image_detail, ImageDetailStatic)
    vampytest.assert_instance(image_detail.url, str)
    vampytest.assert_instance(image_detail.actions, tuple, nullable = True)
    vampytest.assert_instance(image_detail.characters, tuple, nullable = True)
    vampytest.assert_instance(image_detail.creators, tuple, nullable = True)
    vampytest.assert_instance(image_detail.editors, tuple, nullable = True)
    vampytest.assert_instance(image_detail._cache_name, str, nullable = True)


def test__ImageDetailStatic__new():
    """
    Tests whether ``ImageDetailStatic.__new__`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    _assert_fields_set(image_detail)
    vampytest.assert_eq(image_detail.url, URL)


def test__ImageDetailStatic__provider():
    """
    Tests whether ``ImageDetailStatic.provider`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    vampytest.assert_is(image_detail.provider, None)


def test__ImageDetailStatic__tags():
    """
    Tests whether ``ImageDetailStatic.tags`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    vampytest.assert_is(image_detail.tags, None)


def test__ImageDetailStatic__with_provider():
    """
    Tests whether ``ImageDetailStatic.with_provider`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_provider('hey mister')
    vampytest.assert_is(image_detail, output)
    
    
    vampytest.assert_is(image_detail.provider, None)


def test__ImageDetailStatic__with_tags():
    """
    Tests whether ``ImageDetailStatic.with_tags`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_tags(frozenset(('hey', 'mister')))
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_is(image_detail.tags, None)


def test__ImageDetailStatic__repr():
    """
    Tests whether ``ImageDetailStatic.__repr__`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    output = repr(image_detail)
    vampytest.assert_instance(output, str)


def test__ImageDetailStatic__hash():
    """
    Tests whether ``ImageDetailStatic.__hash__`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    output = hash(image_detail)
    vampytest.assert_instance(output, int)


def _iter_options__eq__same_type():
    url_0 = 'https://www.orindance.party/'
    url_1 = 'https://www.orindance.party/?ehy=mister'
    
    yield url_0, url_0, True
    yield url_0, url_1, False


@vampytest._(vampytest.call_from(_iter_options__eq__same_type()).returning_last())
def test__ImageDetailStatic__eq__same_type(url_0, url_1):
    """
    Tests whether ``ImageDetailStatic`` works as intended.
    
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
    image_detail_0 = ImageDetailStatic(url_0)
    image_detail_1 = ImageDetailStatic(url_1)
    
    output = image_detail_0 == image_detail_1
    vampytest.assert_instance(output, bool)
    return output


def test__ImageDetailStatic__eq__different_type():
    """
    Tests whether ``ImageDetailStatic`` works as intended.
    
    Case: Different type.
    """
    image_detail = ImageDetailStatic(URL)
    
    output = image_detail == object()
    vampytest.assert_instance(output, bool)
    vampytest.assert_eq(output, False)


def test__ImageDetailStatic__characters():
    """
    Tests whether ``ImageDetailStatic.characters`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    vampytest.assert_eq(image_detail.characters, None)


def test__ImageDetailStatic__with_character__none():
    """
    Tests whether ``ImageDetailStatic.with_character`` works as intended.
    
    Case: no characters yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (ran_id,))


def test__ImageDetailStatic__with_character__with_character():
    """
    Tests whether ``ImageDetailStatic.with_character`` works as intended.
    
    Case: with characters.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_character(yukari_id)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_character__with_overlapping_characters():
    """
    Tests whether ``ImageDetailStatic.with_character`` works as intended.
    
    Case: with overlapping characters.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_character(ran_id)
    image_detail.with_character(yukari_id)
    output = image_detail.with_character(ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_characters__none():
    """
    Tests whether ``ImageDetailStatic.with_characters`` works as intended.
    
    Case: no characters yet.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_characters(chen_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (chen_id, yukari_id,))


def test__ImageDetailStatic__with_characters__with_character():
    """
    Tests whether ``ImageDetailStatic.with_characters`` works as intended.
    
    Case: with character.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_character(yukari_id)
    output = image_detail.with_characters(chen_id, ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (chen_id, ran_id, yukari_id))


def test__ImageDetailStatic__with_characters__with_overlapping_characters():
    """
    Tests whether ``ImageDetailStatic.with_characters`` works as intended.
    
    Case: with overlapping characters.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_character(ran_id)
    image_detail.with_character(yukari_id)
    output = image_detail.with_characters(chen_id, ran_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.characters, (chen_id, ran_id, yukari_id))


def test__ImageDetailStatic__with_action__none():
    """
    Tests whether ``ImageDetailStatic.with_action`` works as intended.
    
    Case: No actions yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_action__tuple():
    """
    Tests whether ``ImageDetailStatic.with_action`` works as intended.
    
    Case: Using tuple.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_action__with_action():
    """
    Tests whether ``ImageDetailStatic.with_action`` works as intended.
    
    Case: with actions.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_action('lick', ran_id, yukari_id)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_action__with_overlapping_actions():
    """
    Tests whether ``ImageDetailStatic.with_action`` works as intended.
    
    Case: with overlapping actions.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_action('kiss', ran_id, yukari_id)
    image_detail.with_action('lick', ran_id, yukari_id)
    output = image_detail.with_action('kiss', ran_id, yukari_id)
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_actions__none():
    """
    Tests whether ``ImageDetailStatic.with_actions`` works as intended.
    
    Case: no actions yet.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_actions__tuple():
    """
    Tests whether ``ImageDetailStatic.with_actions`` works as intended.
    
    Case: using tuple.
    """
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_actions(
        ('kiss', ran_id, yukari_id),
        ('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (ran_id, yukari_id))


def test__ImageDetailStatic__with_actions__with_action():
    """
    Tests whether ``ImageDetailStatic.with_actions`` works as intended.
    
    Case: with action.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_action('fluff', chen_id, yukari_id)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('fluff', chen_id, yukari_id),
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (chen_id, ran_id, yukari_id))


def test__ImageDetailStatic__with_actions__with_overlapping_actions():
    """
    Tests whether ``ImageDetailStatic.with_actions`` works as intended.
    
    Case: with overlapping actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_action('kiss', ran_id, yukari_id)
    image_detail.with_action('fluff', chen_id, yukari_id)
    output = image_detail.with_actions(
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(
        image_detail.actions,
        (
            ImageDetailAction('fluff', chen_id, yukari_id),
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ),
    )
    vampytest.assert_eq(image_detail.characters, (chen_id, ran_id, yukari_id))


def test__ImageDetailStatic__creators():
    """
    Tests whether ``ImageDetailStatic.creators`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    vampytest.assert_eq(image_detail.creators, None)


def test__ImageDetailStatic__with_creator__none():
    """
    Tests whether ``ImageDetailStatic.with_creator`` works as intended.
    
    Case: no creators yet.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('pudding',),)


def test__ImageDetailStatic__with_creator__with_creator():
    """
    Tests whether ``ImageDetailStatic.with_creator`` works as intended.
    
    Case: with creators.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_creator('lord')
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('lord', 'pudding'))


def test__ImageDetailStatic__with_creator__with_overlapping_creators():
    """
    Tests whether ``ImageDetailStatic.with_creator`` works as intended.
    
    Case: with overlapping creators.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_creator('pudding')
    image_detail.with_creator('lord')
    output = image_detail.with_creator('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('lord', 'pudding'))


def test__ImageDetailStatic__with_creators__none():
    """
    Tests whether ``ImageDetailStatic.with_creators`` works as intended.
    
    Case: no creators yet.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_creators('frog', 'lord')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('frog', 'lord'))


def test__ImageDetailStatic__with_creators__with_creator():
    """
    Tests whether ``ImageDetailStatic.with_creators`` works as intended.
    
    Case: with creator.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_creator('lord')
    output = image_detail.with_creators('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('frog', 'lord', 'pudding'))


def test__ImageDetailStatic__with_creators__with_overlapping_creators():
    """
    Tests whether ``ImageDetailStatic.with_creators`` works as intended.
    
    Case: with overlapping creators.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_creator('pudding')
    image_detail.with_creator('lord')
    output = image_detail.with_creators('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.creators, ('frog', 'lord', 'pudding'))


def test__ImageDetailStatic__editors():
    """
    Tests whether ``ImageDetailStatic.editors`` works as intended.
    """
    image_detail = ImageDetailStatic(URL)
    
    vampytest.assert_eq(image_detail.editors, None)


def test__ImageDetailStatic__with_editor__none():
    """
    Tests whether ``ImageDetailStatic.with_editor`` works as intended.
    
    Case: no editors yet.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('pudding',))


def test__ImageDetailStatic__with_editor__with_editor():
    """
    Tests whether ``ImageDetailStatic.with_editor`` works as intended.
    
    Case: with editors.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_editor('lord')
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('lord', 'pudding'))


def test__ImageDetailStatic__with_editor__with_overlapping_editors():
    """
    Tests whether ``ImageDetailStatic.with_editor`` works as intended.
    
    Case: with overlapping editors.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_editor('pudding')
    image_detail.with_editor('lord')
    output = image_detail.with_editor('pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('lord', 'pudding'))


def test__ImageDetailStatic__with_editors__none():
    """
    Tests whether ``ImageDetailStatic.with_editors`` works as intended.
    
    Case: no editors yet.
    """
    image_detail = ImageDetailStatic(URL)
    output = image_detail.with_editors('frog', 'lord')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('frog', 'lord'))


def test__ImageDetailStatic__with_editors__with_editor():
    """
    Tests whether ``ImageDetailStatic.with_editors`` works as intended.
    
    Case: with editor.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_editor('lord')
    output = image_detail.with_editors('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('frog', 'lord', 'pudding'))


def test__ImageDetailStatic__with_editors__with_overlapping_editors():
    """
    Tests whether ``ImageDetailStatic.with_editors`` works as intended.
    
    Case: with overlapping editors.
    """
    image_detail = ImageDetailStatic(URL)
    image_detail.with_editor('pudding')
    image_detail.with_editor('lord')
    output = image_detail.with_editors('frog', 'pudding')
    vampytest.assert_is(image_detail, output)
    
    vampytest.assert_eq(image_detail.editors, ('frog', 'lord', 'pudding'))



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
        [
            ImageDetailAction('kiss', ran_id, yukari_id),
            ImageDetailAction('lick', ran_id, yukari_id),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options__iter_actions()).returning_last())
def test__ImageDetailStatic__iter_actions(actions):
    """
    Tests whether ``ImageDetailStatic.iter_actions`` works as intended.
    
    Parameters
    ----------
    actions : `list<ImageDetailAction>`
        Actions to create the image detail with.
    
    Returns
    -------
    output : `list<ImageDetailAction>`
    """
    image_detail = ImageDetailStatic(URL)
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
        True,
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
def test__ImageDetailStatic__has_action_tag(actions, action_tag):
    """
    Tests whether ``ImageDetailStatic.has_action_tag`` works as intended.
    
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
    image_detail = ImageDetailStatic(URL)
    image_detail.with_actions(*actions)
    
    output = image_detail.has_action_tag(action_tag)
    vampytest.assert_instance(output, bool)
    return output


def test__ImageDetailStatic__copy():
    """
    Tests whether ``ImageDetailStatic.copy`` works as intended.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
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


def test__ImageDetailStatic__create_action_subset__no_matching_actions():
    """
    Tests whether ``ImageDetailStatic.create_action_subset`` works as intended.
    
    Case: No matching actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_actions(
        ImageDetailAction('hug', chen_id, yukari_id),
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
    )
    
    subset = image_detail.create_action_subset('lick')
    vampytest.assert_is(subset, None)


def test__ImageDetailStatic__create_action_subset__matching_actions():
    """
    Tests whether ``ImageDetailStatic.create_action_subset`` works as intended.
    
    Case: Matching actions.
    """
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic(URL)
    image_detail.with_actions(
        ImageDetailAction('hug', chen_id, yukari_id),
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
    )
    
    subset = image_detail.create_action_subset('kiss')
    vampytest.assert_is_not(subset, None)
    _assert_fields_set(subset)
    
    vampytest.assert_eq(subset.characters, image_detail.characters)
    vampytest.assert_eq(
        subset.actions,
        (
            ImageDetailAction('kiss', chen_id, yukari_id),
            ImageDetailAction('kiss', ran_id, yukari_id),
        ),
    )


def _iter_options__name():
    yield 'https://www.orindance.party/', ''
    yield 'https://www.orindance.party/koishi.png', 'koishi'
    yield 'https://www.orindance.party/koishi-pocky-0000.png', 'koishi-pocky-0000'


@vampytest._(vampytest.call_from(_iter_options__name()).returning_last())
def test__ImageDetailStatic__name(url):
    """
    Tests whether ``ImageDetailStatic.name`` works as intended.
    
    Parameters
    ----------
    url : `str`
        Url to create the image detail with.
    
    Returns
    -------
    output : `list<ImageDetailAction>`
    """
    image_detail = ImageDetailStatic(url)
    
    output = image_detail.name
    vampytest.assert_instance(output, str)
    vampytest.assert_eq(image_detail._cache_name, output)
    return output
