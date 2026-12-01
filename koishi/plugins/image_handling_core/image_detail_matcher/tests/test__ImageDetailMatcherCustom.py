import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_detail import ImageDetailAction, ImageDetailStatic

from ..custom import ImageDetailMatcherCustom


def _assert_fields_set(image_detail_matcher):
    """
    Asserts whether every fields are set of the given image detail matcher.
    
    Parameters
    ----------
    image_detail_matcher : ``ImageDetailMatcherCustom``
        The image detail matcher to assert.
    """
    vampytest.assert_instance(image_detail_matcher, ImageDetailMatcherCustom)
    vampytest.assert_instance(image_detail_matcher.action_tag, str, nullable = True)
    vampytest.assert_instance(image_detail_matcher.source, int)
    vampytest.assert_instance(image_detail_matcher.name, str, nullable = True)
    vampytest.assert_instance(image_detail_matcher.target, int)


def _iter_options__get_match_rate():
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic('https://www.orindance.party/chen-ran-yukari-kick-lick-0000.png')
    image_detail.with_actions(
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    
    yield (
        {
            'action_tag': None,
            'source': 0,
            'name': None,
            'target': 0,
            
        },
        image_detail,
        1,
    )
    
    yield (
        {
            'action_tag': 'fluff',
            'source': 0,
            'name': None,
            'target': 0,
            
        },
        image_detail,
        0,
    )
    
    yield (
        {
            'action_tag': 'kiss',
            'source': ran_id,
            'name': 'chen-ran',
            'target': yukari_id,
            
        },
        image_detail,
        1,
    )
    
    yield (
        {
            'action_tag': 'kiss',
            'source': ran_id,
            'name': None,
            'target': yukari_id,
            
        },
        image_detail,
        1,
    )
    
    yield (
        {
            'action_tag': 'kiss',
            'source': ran_id,
            'name': 'chen-ran',
            'target': yukari_id,
            
        },
        image_detail,
        1,
    )
    
    yield (
        {
            'action_tag': 'kiss',
            'source': ran_id,
            'name': 'miau',
            'target': yukari_id,
            
        },
        image_detail,
        0,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate()).returning_last())
def test__ImageDetailMatcherCustom__get_match_rate(keyword_parameters, image_detail):
    """
    Tests whether ``ImageDetailMatcherCustom.get_match_rate`` works as intended.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    image_detail : ``ImageDetailCustom``
        The image detail to match.
    
    Returns
    -------
    output : `int`
    """
    image_detail_matcher = ImageDetailMatcherCustom(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate(image_detail)
    vampytest.assert_instance(output, int)
    return output


def _iter_options__get_match_rate_action():
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail_action_0 = ImageDetailAction('kiss', ran_id, yukari_id)
    
    yield (
        {
            'action_tag': None,
            'source': 0,
            'name': None,
            'target': 0,
            
        },
        image_detail_action_0,
        1,
    )
    
    yield (
        {
            'action_tag': 'kiss',
            'source': 0,
            'name': None,
            'target': 0,
            
        },
        image_detail_action_0,
        1,
    )
    
    yield (
        {
            'action_tag': 'lick',
            'source': 0,
            'name': None,
            'target': 0,
            
        },
        image_detail_action_0,
        0,
    )
    
    yield (
        {
            'action_tag': None,
            'source': ran_id,
            'name': None,
            'target': 0,
            
        },
        image_detail_action_0,
        1,
    )
    
    yield (
        {
            'action_tag': None,
            'source': chen_id,
            'name': None,
            'target': 0,
            
        },
        image_detail_action_0,
        0,
    )
    
    yield (
        {
            'action_tag': None,
            'source': 0,
            'name': None,
            'target': yukari_id,
            
        },
        image_detail_action_0,
        1,
    )
    
    yield (
        {
            'action_tag': None,
            'source': 0,
            'name': None,
            'target': chen_id,
            
        },
        image_detail_action_0,
        0,
    )
    
    # Name does not affects this function.
    yield (
        {
            'action_tag': None,
            'source': 0,
            'name': 'hey-mister',
            'target': 0,
            
        },
        image_detail_action_0,
        1,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate_action()).returning_last())
def test__ImageDetailMatcherCustom__get_match_rate_action(keyword_parameters, image_detail_action):
    """
    Tests whether ``ImageDetailMatcherCustom.get_match_rate_action`` works as intended.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    image_detail_action : ``ImageDetailAction``
        The image detail action to match.
    
    Returns
    -------
    output : `int`
    """
    image_detail_matcher = ImageDetailMatcherCustom(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate_action(image_detail_action)
    vampytest.assert_instance(output, int)
    return output
