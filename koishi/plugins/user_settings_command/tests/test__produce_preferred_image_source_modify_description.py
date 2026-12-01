import vampytest

from ...user_settings_core import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU

from ..content_building import produce_preferred_image_source_modify_description


def _iter_options():
    yield (
        USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
        0,
        'Preferred image source: touhou -> \\*none\\*',
    )
    
    yield (
        0,
        USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU,
        'Preferred image source: \\*none\\* -> touhou',
    )
    

@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_preferred_image_source_modify_description(previous, new):
    parts = [*produce_preferred_image_source_modify_description(previous, new)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
