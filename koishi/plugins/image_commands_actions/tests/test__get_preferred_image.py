import vampytest
from hata import User

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_handling_core import ImageDetailStatic, ImageHandlerStatic
from ...user_settings_core import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU, user_settings_create_with_specification

from ..character_preference import get_preferred_image


def _iter_options():
    orin_id = get_touhou_character_by_system_name('kaenbyou_rin').id
    koishi_id = get_touhou_character_by_system_name('komeiji_koishi').id
    satori_id = get_touhou_character_by_system_name('komeiji_satori').id
    
    user_id_0 = 202309170073
    user_id_1 = 202309170074
    
    user_0 = User.precreate(user_id_0)
    user_1 = User.precreate(user_id_1)
    
    image_detail_0 = ImageDetailStatic(
        'https://orindance.party/',
    ).with_action(
        'kiss', koishi_id, satori_id,
    )
    
    image_detail_1 = ImageDetailStatic(
        'https://orindance.party/',
    ).with_actions(
        ('kiss', satori_id, orin_id),
        ('kiss', orin_id, satori_id),
    )
    
    image_detail_2 = ImageDetailStatic(
        'https://orindance.party/'
    ).with_action(
        'kiss', koishi_id, orin_id
    )
    
    image_detail_3 = ImageDetailStatic(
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
        ],
    )
    
    yield (
        image_handler,
        user_0,
        [user_1],
        [],
        None,
    )

    yield (
        image_handler,
        user_0,
        [],
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (satori_id,),
            ),
        ],
        image_detail_1,
    )

    yield (
        image_handler,
        user_0,
        [user_1],
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (satori_id,),
            ),
        ],
        image_detail_1,
    )

    yield (
        image_handler,
        user_0,
        [user_1],
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (koishi_id,),
            ),
            user_settings_create_with_specification(
                user_id_1,
                preferred_touhou_character_id_listing = (orin_id,),
            ),
        ],
        image_detail_2,
    )

    yield (
        image_handler,
        user_0,
        [user_1],
        [
            user_settings_create_with_specification(
                user_id_0,
                preferred_touhou_character_id_listing = (orin_id,),
            ),
            user_settings_create_with_specification(
                user_id_1,
                preferred_touhou_character_id_listing = (satori_id,),
            ),
        ],
        image_detail_1,
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
async def test__get_preferred_image(image_handler, source_user, target_users, user_settings_listing):
    """
    Tests whether ``get_preferred_image`` works as intended.
    
    This function is a coroutine.
    
    Parameters
    ----------
    image_handler : `ImageHandlerBase`
        Image handler.
    source_user : ``ClientUserBase``
        Source user.
    target_users : `set<ClientUserBase>`
        Target users(s).
    user_settings_listing : `list<USerSettings>`
        The queried user settings.
    
    Returns
    -------
    selected : `None | ImageDetailBase`
        The selected image detail.
    """
    query_called = False
    called_with_user_ids = False
    
    async def query(user_ids):
        nonlocal query_called
        nonlocal called_with_user_ids
        nonlocal user_settings_listing
        
        query_called = True
        called_with_user_ids = user_ids
        return user_settings_listing
    
    
    mocked = vampytest.mock_globals(
        get_preferred_image,
        2,
        OPTIMAL_GROUP_LENGTH = 1,
        user_settings_get_many = query,
    )
    
    output = await mocked(image_handler, source_user, target_users)
    
    vampytest.assert_true(query_called)
    vampytest.assert_instance(called_with_user_ids, list)
    vampytest.assert_eq({*called_with_user_ids}, {source_user.id, *(user.id for user in target_users)})
    
    return output
