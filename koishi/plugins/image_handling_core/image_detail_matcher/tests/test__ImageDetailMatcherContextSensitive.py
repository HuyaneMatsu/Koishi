import vampytest

from .....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_detail import ImageDetailAction, ImageDetailStatic

from ..constants import WEIGHT_DIRECT_MATCH, WEIGHT_NONE_MATCH, WEIGHT_OPPOSITE_MATCH
from ..context_sensitive import ImageDetailMatcherContextSensitive


def _assert_fields_set(image_detail_matcher):
    """
    Asserts whether every fields are set of the given image detail matcher.
    
    Parameters
    ----------
    image_detail_matcher : ``ImageDetailMatcherContextSensitive``
        The image detail matcher to assert.
    """
    vampytest.assert_instance(image_detail_matcher, ImageDetailMatcherContextSensitive)
    vampytest.assert_instance(image_detail_matcher.sources, set, nullable = True)
    vampytest.assert_instance(image_detail_matcher.targets, set, nullable = True)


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
        {
            'sources': {chen_id},
            'targets': {ran_id, yukari_id},
        },
        image_detail,
        WEIGHT_DIRECT_MATCH + WEIGHT_DIRECT_MATCH,
    )
    
    yield (
        {
            'sources': {chen_id},
            'targets': {ran_id},
        },
        image_detail,
        WEIGHT_DIRECT_MATCH + 0,
    )
    
    yield (
        {
            'sources': {yukari_id},
            'targets': {chen_id},
        },
        image_detail,
        0 + 0,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate()).returning_last())
def test__ImageDetailMatcherContextSensitive__get_match_rate(keyword_parameters, image_detail):
    """
    Tests whether ``ImageDetailMatcherContextSensitive.get_match_rate`` works as intended.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    image_detail : ``ImageDetailContextSensitive``
        The image detail to match.
    
    Returns
    -------
    output : `int`
    """
    image_detail_matcher = ImageDetailMatcherContextSensitive(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate(image_detail)
    vampytest.assert_instance(output, int)
    return output


def _iter_options__get_match_rate_action():
    chen_id = get_touhou_character_by_system_name('chen').id
    ran_id = get_touhou_character_by_system_name('yakumo_ran').id
    yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
    
    image_detail_action_0 = ImageDetailAction('kiss', ran_id, yukari_id)
    image_detail_action_1 = ImageDetailAction('kiss', ran_id, 0)
    
    yield (
        {
            'sources': {chen_id},
            'targets': {ran_id, yukari_id},
        },
        image_detail_action_0,
        0 + WEIGHT_DIRECT_MATCH + WEIGHT_OPPOSITE_MATCH,
    )
    
    yield (
        {
            'sources': {ran_id},
            'targets': {yukari_id},
        },
        image_detail_action_0,
        WEIGHT_DIRECT_MATCH + WEIGHT_DIRECT_MATCH,
    )
    
    yield (
        {
            'sources': None,
            'targets': None,
        },
        image_detail_action_0,
        0 + 0,
    )
    
    yield (
        {
            'sources': None,
            'targets': None,
        },
        image_detail_action_1,
        0 + WEIGHT_NONE_MATCH,
    )
    
    yield (
        {
            'sources': {ran_id},
            'targets': None,
        },
        image_detail_action_1,
        WEIGHT_DIRECT_MATCH + WEIGHT_NONE_MATCH,
    )


@vampytest._(vampytest.call_from(_iter_options__get_match_rate_action()).returning_last())
def test__ImageDetailMatcherContextSensitive__get_match_rate_action(keyword_parameters, image_detail_action):
    """
    Tests whether ``ImageDetailMatcherContextSensitive.get_match_rate_action`` works as intended.
    
    Parameters
    ----------
    keyword_parameters_0 : `dict<str, object>`
        Keyword parameters to create instance with.
    image_detail_action : ``ImageDetailContextSensitive``
        The image detail action to match.
    
    Returns
    -------
    output : `int`
    """
    image_detail_matcher = ImageDetailMatcherContextSensitive(**keyword_parameters)
    
    output = image_detail_matcher.get_match_rate_action(image_detail_action)
    vampytest.assert_instance(output, int)
    return output
