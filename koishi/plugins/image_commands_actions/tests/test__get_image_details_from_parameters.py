import vampytest

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_handling_core import ImageDetailAction

from ..action_filtering import (
    PARAMETER_NAME_ACTION_TAG, PARAMETER_NAME_NAME, PARAMETER_NAME_SOURCE, PARAMETER_NAME_TARGET, PARAMETER_WILD_CARD,
    get_image_details_from_parameters
)
from ..asset_listings import TOUHOU_ACTION_ALL
from ..asset_listings.constants import ACTION_TAG_HUG


def _iter_options():
    orin_id = get_touhou_character_by_system_name('kaenbyou_rin').id
    okuu_id = get_touhou_character_by_system_name('reiuji_utsuho').id
    
    yield (
        {},
        (
            0,
            0,
            None,
        ),
    )
    yield (
        {
            PARAMETER_NAME_ACTION_TAG: PARAMETER_WILD_CARD,
            PARAMETER_NAME_SOURCE: PARAMETER_WILD_CARD,
            PARAMETER_NAME_TARGET: PARAMETER_WILD_CARD,
            PARAMETER_NAME_NAME: PARAMETER_WILD_CARD,
        },
        (
            0,
            0,
            None,
        ),
    )
    
    action = ImageDetailAction(ACTION_TAG_HUG, orin_id, okuu_id)
    
    yield (
        {
            PARAMETER_NAME_ACTION_TAG: 'hug',
            PARAMETER_NAME_SOURCE: 'Kaenbyou Rin',
            PARAMETER_NAME_TARGET: 'Reiuji Utsuho',
            PARAMETER_NAME_NAME: 'ok',
        },
        (
            orin_id,
            okuu_id,
            [
                image_detail for image_detail in TOUHOU_ACTION_ALL.iter_character_filterable()
                if image_detail.name.startswith('okuu-orin-hug-') and (action in image_detail.iter_actions())
            ],
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_image_details_from_parameters(parameters):
    """
    Tests whether ``get_image_details_from_parameters`` works as intended.
    
    Parameters
    ----------
    parameters : `dict<str, object>`
        Parameters to filter for.
    
    Returns
    -------
    output : `(int, int, None | list<ImageDetailBase>)`
    """
    output = get_image_details_from_parameters(parameters)
    vampytest.assert_instance(output, tuple)
    vampytest.assert_eq(len(output), 3)
    
    source, target, image_details = output
    vampytest.assert_instance(source, int)
    vampytest.assert_instance(target, int)
    vampytest.assert_instance(image_details, list)
    
    if image_details == TOUHOU_ACTION_ALL._images:
        image_details = None
    
    return source, target, image_details
