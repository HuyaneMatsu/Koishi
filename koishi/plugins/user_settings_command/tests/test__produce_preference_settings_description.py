import vampytest
from hata import User

from ...user_settings_core import (
    USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NAME_TOUHOU, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
    user_settings_create_with_specification
)

from ..content_building import produce_preference_settings_description


def _iter_options():
    user_id = 202510080001
    
    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_client_id = 202510080002,
        preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
    )
    
    yield (
        user_settings,
        0,
        {},
        (
            f'### Other preferences\n'
            f'- preferred client: \\*none\\*\n'
            f'- preferred image source: {USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NAME_TOUHOU!s}\n'
            f'- preferred touhou characters: \\*none\\*'
        ),
    )
    
    user_id = 202510080003
    preferred_client_id = 202510080004
    preferred_client_name = 'pudding'
    preferred_client = User.precreate(
        preferred_client_id,
        name = preferred_client_name,
    )
    
    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_client_id = preferred_client_id,
    )
    
    yield (
        user_settings,
        0,
        {
            preferred_client_id: preferred_client,
        },
        (
            f'### Other preferences\n'
            f'- preferred client: {preferred_client_name!s}\n'
            f'- preferred image source: \\*none\\*\n'
            f'- preferred touhou characters: \\*none\\*'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_preference_settings_description(user_settings, guild_id, clients_patch):
    mocked = vampytest.mock_globals(
        produce_preference_settings_description,
        CLIENTS = clients_patch,
    )
    
    output = [*mocked(user_settings, guild_id)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
