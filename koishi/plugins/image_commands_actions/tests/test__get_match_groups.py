import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_handling_core import (
    ImageDetailMatcherContextSensitive, ImageDetailStatic, ImageHandlerStatic, WEIGHT_DIRECT_MATCH,
    WEIGHT_OPPOSITE_MATCH
)
from ...user_settings_core import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU

from ..character_preference import get_match_groups


def _iter_options():
    orin_id = get_touhou_character_by_system_name('kaenbyou_rin').id
    koishi_id = get_touhou_character_by_system_name('komeiji_koishi').id
    satori_id = get_touhou_character_by_system_name('komeiji_satori').id
    sakuya_id = get_touhou_character_by_system_name('izayoi_sakuya').id
    
    
    image_detail_0 = ImageDetailStatic(
        'https://orindance.party/',
    ).with_action(
        'kiss', koishi_id, satori_id,
    )
    
    image_detail_1 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', satori_id, koishi_id,
    )
    
    image_detail_2 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_actions(
        ('kiss', koishi_id, satori_id),
        ('kiss', satori_id, koishi_id),
    )
    
    image_detail_3 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', koishi_id, orin_id
    )
    
    image_detail_4 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', satori_id, orin_id
    )
    
    image_detail_5 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', orin_id, satori_id,
    )
    
    image_detail_6 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', orin_id, koishi_id,
    )
    
    image_handler = ImageHandlerStatic(
        USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
        [
            image_detail_0,
            image_detail_1,
            image_detail_2,
            image_detail_3,
            image_detail_4,
            image_detail_5,
            image_detail_6,
        ],
    )
    
    yield (
        image_handler,
        {
            koishi_id,
        },
        None,
        {
            WEIGHT_DIRECT_MATCH + 0: [image_detail_0, image_detail_2, image_detail_3],
        },
    )

    yield (
        image_handler,
        {
            koishi_id,
        },
        {
            satori_id,
        },
        {
            WEIGHT_DIRECT_MATCH + WEIGHT_DIRECT_MATCH : [image_detail_3, image_detail_5],
            WEIGHT_DIRECT_MATCH + 0 : [image_detail_0, image_detail_2],
        },
    )
    
    yield (
        image_handler,
        {
            sakuya_id,
        },
        None,
        {},
    )
    
    # Not optimal
    yield (
        image_handler,
        {
            koishi_id,
        },
        {
            koishi_id,
        },
        {
            WEIGHT_DIRECT_MATCH + 0 + WEIGHT_OPPOSITE_MATCH: [
                image_detail_0, image_detail_1, image_detail_2, image_detail_3, image_detail_6
            ],
        },
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_match_groups(image_handler, source_character_ids, target_character_ids):
    """
    Tests whether ``get_match_groups`` works as intended.
    
    Parameters
    ----------
    image_handler : `ImageHandlerBase`
    source_character_ids : `None | set<int>`
    target_character_ids : `None | set<int>`
    
    Returns
    -------
    match_groups_by_weight : `dict<int, list<ImageDetailBase>>`
    """
    matcher = ImageDetailMatcherContextSensitive(source_character_ids, target_character_ids)
    return get_match_groups(image_handler, matcher)
