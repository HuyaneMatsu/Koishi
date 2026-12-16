import vampytest

from ...user_settings_core import (
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_TYPE,
    USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_DECREASING, inventory_configuration_data_build
)

from ..content_building import produce_inventory_configuration_description


def _iter_options():
    yield (
        None,
        (
            '### Inventory configuration\n'
            '- sort by: \\*none\\*\n'
            '- sort order: \\*none\\*'
        ),
    )
    
    yield (
        inventory_configuration_data_build([
            (
                USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,
                USER_SETTINGS_INVENTORY_SORT_BY_VALUE_TYPE,
            ),
            (
                USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER,
                USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_DECREASING,
            ),
        ]),
        (
            '### Inventory configuration\n'
            '- sort by: type\n'
            '- sort order: decreasing'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_inventory_configuration_description(inventor_configuration_data):
    parts =  [*produce_inventory_configuration_description(inventor_configuration_data)]
    
    for part in parts:
        vampytest.assert_instance(part, str)
    
    return ''.join(parts)
