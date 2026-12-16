__all__ = ('command_user_inventory',)

from ..inventory_core import get_inventory
from ..user_settings_core import (
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER, USER_SETTINGS_INVENTORY_SORT_BY_PARTS,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NAME, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NONE,
    USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS, USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_INCREASING,
    USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_NONE, inventory_configuration_data_iter, user_settings_get,
    user_settings_save, user_settings_set_inventory_configuration
)
from ..user_stats_core import user_stats_calculate, user_stats_get

from .component_building import build_inventory_view_components
from .paging import get_inventory_page


async def command_user_inventory(
    client,
    interaction_event,
    sort_by : (
        [(name, value) for value, name in USER_SETTINGS_INVENTORY_SORT_BY_PARTS],
        'How to sort the items.',
    ) = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NONE,
    sort_order : (
        [(name, value) for value, name in USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS],
        'Sort ordering.',
    ) = USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_NONE,
):
    """
    Displays your inventory.
    
    This function is a coroutine generator.
    
    Parameters
    ----------
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    sort_by : `int` = `SORT_BY_DEFAULT`, Optional
        How to sort the items.
    
    sort_order : `int` = `SORT_ORDER_DEFAULT`, Optional
        Sort ordering.
    
    Returns
    -------
    response : ``InteractionResponse``
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        False,
    )
    
    user = interaction_event.user
    
    user_stats = await user_stats_get(user.id)
    user_settings = await user_settings_get(user.id)
    
    previous_sort_by = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NONE
    previous_sort_order = USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_NONE
    for configuration_identifier, configuration_value in inventory_configuration_data_iter(
        user_settings.inventory_configuration_data
    ):
        if configuration_identifier == USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY:
            previous_sort_by = configuration_value
            continue
        
        if configuration_identifier == USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER:
            previous_sort_order = configuration_value
            continue
    
    user_settings_modified = False
    
    if sort_by:
        if sort_by != previous_sort_by:
            user_settings_modified = True
            user_settings_set_inventory_configuration(
                user_settings, USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY, sort_by
            )
    else:
        sort_by = previous_sort_by
        if not sort_by:
            sort_by = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NAME
    
    if sort_order:
        if sort_order != previous_sort_order:
            user_settings_modified = True
            user_settings_set_inventory_configuration(
                user_settings, USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER, sort_order
            )
    else:
        sort_order = previous_sort_order
        if not sort_order:
            sort_order = USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_INCREASING
    
    if user_settings_modified:
        await user_settings_save(user_settings)
    
    
    inventory = await get_inventory(user.id)
    item_entries, page_count = get_inventory_page(inventory, sort_by, sort_order, 0)
    
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_inventory_view_components(
            user,
            interaction_event.guild_id,
            item_entries,
            sort_by,
            sort_order,
            0,
            page_count,
            inventory.weight,
            user_stats_calculate(user_stats).extra_inventory,
        ),
    )
