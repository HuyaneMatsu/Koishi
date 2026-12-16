import vampytest
from hata import Component, create_button, create_row, create_separator, create_text_display

from ...adventure_core import (
    ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, LOCATIONS, LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS,
    LOOT_STATE_SUCCESS, TARGETS, TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, adventure_action_create,
    adventure_create, loot_data_build
)
from ...item_core import ITEM_ID_SCARLET_ONION, get_item_nullable

from ..component_building import build_adventure_action_notification_components
from ..constants import ADVENTURE_VIEW_MODE_DEFAULT, ADVENTURE_VIEW_MODE_DETAILED


def _iter_options():
    item_onion = get_item_nullable(ITEM_ID_SCARLET_ONION)
    assert item_onion is not None
    
    adventure_entry_id = 9998
    user_id = 202608190002
    
    adventure_action = adventure_action_create(
        ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        1463184000,
        None,
        None,
        0,
        0,
    )
    
    adventure = adventure_create(
        user_id,
        LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS,
        TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        0,
        0,
        None,
        0,
        0,
        0,
    )
    adventure.entry_id = adventure_entry_id
    adventure.action_listing = [adventure_action]
    
    yield (
        adventure,
        1,
        1200,
        1000,
        True,
        [
            create_text_display(
                f'### Gardening at {LOCATIONS[LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS].name} for '
                f'{TARGETS[TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION].name}'
            ),
            create_separator(),
            create_text_display(
                f'### Total\n'
                f'Energy: 0 / 0\n'
                f'Time: 0 second / 0 second\n'
                f'Used inventory: 1 / 1.2 kg'
            ),
            create_separator(),
            create_row(
                create_button(
                    'View adventure',
                    enabled = True,
                    custom_id = (
                        f'adventure.view.{user_id:x}.{adventure_entry_id:x}.{ADVENTURE_VIEW_MODE_DEFAULT:x}.'
                        f'{False:x}.{0:x}'
                    ),
                ),
                create_button(
                    'View adventure (detailed)',
                    enabled = True,
                    custom_id = (
                        f'adventure.view.{user_id:x}.{adventure_entry_id:x}.{ADVENTURE_VIEW_MODE_DETAILED:x}.'
                        f'{False:x}.{0:x}'
                    ),
                ),
                create_button(
                    'I don\'t want notifs, nya!!',
                    custom_id = 'user_settings.notification_flags.change.7.0',
                ),
            ),
        ],
    )
    
    
    adventure_entry_id = 9999
    user_id = 202608190003
    
    adventure_action_0 = adventure_action_create(
        ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        1463184000,
        None,
        loot_data_build([
            (LOOT_STATE_SUCCESS, ITEM_ID_SCARLET_ONION, 5),
        ]),
        5,
        10,
    )
    
    adventure_action_1 = adventure_action_create(
        ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        1463184000,
        None,
        loot_data_build([
            (LOOT_STATE_SUCCESS, ITEM_ID_SCARLET_ONION, 6),
        ]),
        5,
        10,
    )
    
    adventure_action_2 = adventure_action_create(
        ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        1463184000,
        None,
        loot_data_build([
            (LOOT_STATE_SUCCESS, ITEM_ID_SCARLET_ONION, 7),
        ]),
        5,
        10,
    )
    
    adventure = adventure_create(
        user_id,
        LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS,
        TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        0,
        0,
        None,
        0,
        0,
        0,
    )
    adventure.entry_id = adventure_entry_id
    adventure.action_listing = [adventure_action_0, adventure_action_1, adventure_action_2]
    
    yield (
        adventure,
        2,
        1200,
        1000,
        False,
        [
            create_text_display(
                f'### Gardening at {LOCATIONS[LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS].name} for '
                f'{TARGETS[TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION].name}\n'
                f'Weight: {6 * item_onion.weight / 1000:.02f} kg\n'
                f'Health lost: 5\n'
                f'Energy used: 10\n'
                f'### Loot (this step):\n'
                f'- {item_onion.emoji} {item_onion.name} x6 ({6 * item_onion.weight / 1000:.02f} kg)'
            ),
            create_separator(),
            create_text_display(
                f'### Gardening at {LOCATIONS[LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS].name} for '
                f'{TARGETS[TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION].name}\n'
                f'Weight: {7 * item_onion.weight / 1000:.02f} kg\n'
                f'Health lost: 5\n'
                f'Energy used: 10\n'
                f'### Loot (this step):\n'
                f'- {item_onion.emoji} {item_onion.name} x7 ({7 * item_onion.weight / 1000:.02f} kg)'
            ),
            create_separator(),
            create_text_display(
                f'### Total\n'
                f'Energy: 0 / 0\n'
                f'Time: 0 second / 0 second\n'
                f'Used inventory: 1 / 1.2 kg\n'
                f'### Total loot:\n'
                f'- {item_onion.emoji} {item_onion.name} x18 ({18 * item_onion.weight / 1000:.02f} kg)'
            ),
            create_separator(),
            create_row(
                create_button(
                    'View adventure',
                    enabled = True,
                    custom_id = (
                        f'adventure.view.{user_id:x}.{adventure_entry_id:x}.{ADVENTURE_VIEW_MODE_DEFAULT:x}.'
                        f'{False:x}.{0:x}'
                    ),
                ),
                create_button(
                    'View adventure (detailed)',
                    enabled = True,
                    custom_id = (
                        f'adventure.view.{user_id:x}.{adventure_entry_id:x}.{ADVENTURE_VIEW_MODE_DETAILED:x}.'
                        f'{False:x}.{0:x}'
                    ),
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_adventure_action_notification_components(
    adventure, action_added_count, inventory_total, inventory_exhausted, add_disable_notifications_button
):
    output = build_adventure_action_notification_components(
        adventure, action_added_count, inventory_total, inventory_exhausted, add_disable_notifications_button
    )
    
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    
    return output
