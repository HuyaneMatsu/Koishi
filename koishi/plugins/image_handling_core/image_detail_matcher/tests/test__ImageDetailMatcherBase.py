import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_detail import ImageDetailAction, ImageDetailStatic

from ..base import ImageDetailMatcherBase


def _assert_fields_set(image_detail_matcher):
    """
    Asserts whether every fields are set of the given image detail matcher.
    
    Parameters
    ----------
    image_detail_matcher : ``ImageDetailMatcherBase``
        The image detail matcher to assert.
    """
    vampytest.assert_instance(image_detail_matcher, ImageDetailMatcherBase)


def test__ImageDetailMatcherBase__new():
    """
    Tests whether ``ImageDetailMatcherBase.__new__`` works as intended.
    """
    image_detail_matcher = ImageDetailMatcherBase()
    _assert_fields_set(image_detail_matcher)


def _iter_options__get_match_rate():
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail = ImageDetailStatic('https://www.orindance.party/')
    image_detail.with_actions(
        ImageDetailAction('kiss', chen_id, yukari_id),
        ImageDetailAction('kiss', ran_id, yukari_id),
        ImageDetailAction('lick', ran_id, yukari_id),
    )
    
    yield (
        {},
        image_detail,
        0,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate()).returning_last())
def test__ImageDetailMatcherBase__get_match_rate(keyword_parameters, image_detail):
    """
    Tests whether ``ImageDetailMatcherBase.get_match_rate`` works as intended.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    image_detail : ``ImageDetailBase``
        The image detail to match.
    
    Returns
    -------
    output : `int`
    """
    image_detail_matcher = ImageDetailMatcherBase(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate(image_detail)
    vampytest.assert_instance(output, int)
    return output



def _iter_options__get_match_rate_action():
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail_action = ImageDetailAction('kiss', ran_id, yukari_id)
    
    yield (
        {},
        image_detail_action,
        0,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate_action()).returning_last())
def test__ImageDetailMatcherBase__get_match_rate_action(keyword_parameters, image_detail_action):
    """
    Tests whether ``ImageDetailMatcherBase.get_match_rate_action`` works as intended.
    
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
    image_detail_matcher = ImageDetailMatcherBase(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate_action(image_detail_action)
    vampytest.assert_instance(output, int)
    return output
