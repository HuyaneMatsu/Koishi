import vampytest

from ...adventure_core import (
    LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS, TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, adventure_create,
    adventure_action_create, ACTION_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, LOOT_STATE_SUCCESS,
    loot_data_build
)
from ...item_core import ITEM_ID_SCARLET_ONION, get_item_nullable

from ..content_building import produce_adventure_action_notification_section_adventure


def _iter_options():
    item_onion = get_item_nullable(ITEM_ID_SCARLET_ONION)
    assert item_onion is not None
    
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
    
    adventure = adventure_create(
        202611300000,
        LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS,
        TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION,
        0,
        0,
        None,
        3600 * 6,
        0,
        200,
    )
    
    adventure.action_listing = [adventure_action_0, adventure_action_1]
    adventure.energy_exhausted = 170
    adventure.updated_at = adventure.created_at + 3600 * 2
    
    yield (
        adventure,
        1,
        3,
        1200,
        1000,
        (
            f'### Total\n'
            f'Energy: 30 / 200\n'
            f'Time: 2 hours / 6 hours\n'
            f'Used inventory: 1 / 1.2 kg\n'
            f'### Total loot:\n'
            f'- {item_onion.emoji} {item_onion.name} x11 ({11 * item_onion.weight / 1000:.02f} kg)'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_adventure_action_notification_section_adventure(
    adventure, start_index, end_index, inventory_total, inventory_exhausted
):
    parts = [*produce_adventure_action_notification_section_adventure(
        adventure, start_index, end_index, inventory_total, inventory_exhausted
    )]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
