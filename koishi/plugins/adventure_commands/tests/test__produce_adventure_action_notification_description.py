import vampytest

from ...adventure_core import (
    LOCATION_ID_HUMAN_VILLAGE_OUTSKIRTS, TARGET_ID_HUMAN_VILLAGE_OUTSKIRTS_GARDENING_SCARLET_ONION, adventure_create
)

from ..content_building import produce_adventure_action_notification_description


def _iter_options():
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
    adventure.energy_exhausted = 170
    adventure.updated_at = adventure.created_at + 3600 * 2
    
    yield (
        adventure,
        1200,
        1000,
        (
            'Energy: 30 / 200\n'
            'Time: 2 hours / 6 hours\n'
            'Used inventory: 1 / 1.2 kg'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_adventure_action_notification_description(adventure, inventory_total, inventory_exhausted):
    parts = [*produce_adventure_action_notification_description(adventure, inventory_total, inventory_exhausted)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
