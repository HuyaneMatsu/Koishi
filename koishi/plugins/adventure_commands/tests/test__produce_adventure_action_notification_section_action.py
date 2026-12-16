import vampytest

from ...adventure_core import (
    LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS, LOCATIONS, ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
    TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, TARGETS, adventure_action_create, adventure_create,
    loot_data_build, LOOT_STATE_SUCCESS
)
from ...item_core import ITEM_ID_SCARLET_ONION, get_item_nullable

from ..content_building import produce_adventure_action_notification_section_action


def _iter_options():
    item_onion = get_item_nullable(ITEM_ID_SCARLET_ONION)
    assert item_onion is not None
    
    created_at = 1463184000
    adventure_entry_id = 9993
    
    adventure_action = adventure_action_create(
        ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        created_at,
        None,
        loot_data_build([
            (LOOT_STATE_SUCCESS, ITEM_ID_SCARLET_ONION, 7),
        ]),
        20,
        21,
    )
    
    adventure = adventure_create(
        202608190000,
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
    adventure.action_listing = [adventure]
    
    yield (
        adventure,
        adventure_action,
        (
            f'### Gardening at {LOCATIONS[LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS].name} for '
            f'{TARGETS[TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION].name}\n'
            f'Weight: {item_onion.weight * 7 / 1000:.02f} kg\n'
            f'Health lost: 20\n'
            f'Energy used: 21\n'
            f'### Loot (this step):\n'
            f'- {item_onion.emoji} {item_onion.name} x7 ({7 * item_onion.weight / 1000:.02f} kg)'
        ),
    )
    
    adventure_entry_id = 9993
    
    adventure_action = adventure_action_create(
        999999,
        created_at,
        None,
        None,
        0,
        0,
    )
    
    adventure = adventure_create(
        202608190001,
        9999,
        9999,
        0,
        0,
        None,
        0,
        0,
        0,
    )
    adventure.entry_id = adventure_entry_id
    adventure.action_listing = [adventure]
    
    yield (
        adventure,
        adventure_action,
        '### Unknown at unknown for unknown',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_adventure_action_notification_section_action(adventure, adventure_action):
    output = [*produce_adventure_action_notification_section_action(adventure, adventure_action)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
