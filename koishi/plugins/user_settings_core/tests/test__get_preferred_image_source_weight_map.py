import vampytest

from ...user_settings_core import user_settings_create_with_specification

from ..constants import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
from ..utils import get_preferred_image_source_weight_map


async def test__get_preferred_image_source_weight_map():
    user_id_0 = 202404280000
    user_id_1 = 202404280001
    user_id_2 = 202404280002
    user_ids = [user_id_0, user_id_1, user_id_2]
    
    user_settings = [
        user_settings_create_with_specification(
            user_id_0,
            preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE,
        ),
        user_settings_create_with_specification(
            user_id_1,
            preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
        ),
        user_settings_create_with_specification(
            user_id_2,
            preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
        ),
    ]
    
    async def mock_user_settings_get_many(input_user_ids):
        nonlocal user_ids
        nonlocal user_settings
        
        vampytest.assert_eq(user_ids, input_user_ids)
        return user_settings
    
    
    mocked = vampytest.mock_globals(
        get_preferred_image_source_weight_map,
        user_settings_get_many = mock_user_settings_get_many,
    )
    
    output = await mocked(user_ids)
    
    vampytest.assert_instance(output, dict)
    vampytest.assert_eq(
        output,
        {
            USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE: 1.0,
            USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU: 2.0,
        },
    )
