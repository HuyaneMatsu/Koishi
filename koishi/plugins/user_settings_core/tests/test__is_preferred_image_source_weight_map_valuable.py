import vampytest

from ..constants import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
from ..utils import is_preferred_image_source_weight_map_valuable


def _iter_options():
    yield {}, False
    yield {USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE: 1.0}, False
    yield {USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU: 1.0}, True
    yield {USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE: 1.0, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU: 1.0}, True


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__is_preferred_image_source_weight_map_valuable(weight_map):
    output = is_preferred_image_source_weight_map_valuable(weight_map)
    vampytest.assert_instance(output, int)
    return True if output else False
