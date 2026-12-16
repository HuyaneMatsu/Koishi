import vampytest

from ....inventory_core import Inventory
from ....item_core import ITEM_ID_PEACH, ITEM_ID_STRAWBERRY, get_item_nullable, ITEM_ID_RULER, ITEM_ID_HUMAN_BODY
from ....loot_core import loot_accumulation_copy, loot_accumulation_create
from ....user_stats_core import user_stats_calculate, user_stats_create

from ...adventure import (
    LOOT_STATE_LOST_DUE_FULL_INVENTORY, LOOT_STATE_LOST_DUE_LOW_ENERGY, LOOT_STATE_SUCCESS, adventure_create,
    LOOT_STATE_ENSURED_FOR_BUTCHERING
)

from ..helpers import accumulate_looted_items


def _iter_options():
    item_strawberry = get_item_nullable(ITEM_ID_STRAWBERRY)
    
    user_id_0 = 202507310000
    
    adventure_0 = adventure_create(
        user_id_0,
        9999,
        0,
        0,
        0,
        None,
        0,
        0,
        200,
    )
    
    user_stats_0 = user_stats_create(
        user_id_0,
    )
    user_stats_0.stat_housewife = 10
    user_stats_0.stat_cuteness = 10
    user_stats_0.stat_bedroom = 10
    user_stats_0.stat_charm = 10
    user_stats_0.stat_loyalty = 10
    
    inventory_0 = Inventory(
        user_id_0,
    )
    
    # no items.
    yield (
        'No items',
        adventure_0,
        user_stats_0,
        inventory_0,
        [],
        (
            [],
            0,
        ),
    )
    
    # all items pass
    yield (
        'All items pass',
        adventure_0,
        user_stats_0,
        inventory_0,
        [
            loot_accumulation_create(ITEM_ID_PEACH, 20, 45 << 16, 4 << 16),
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 2, 5 << 16, 5 << 16),
        ],
        (
            [
                (LOOT_STATE_SUCCESS, ITEM_ID_PEACH, 20),
                (LOOT_STATE_SUCCESS, ITEM_ID_STRAWBERRY, 2),
            ],
            90,
        ),
    )
    
    # Negative energy
    adventure_1 = adventure_create(
        user_id_0,
        9999,
        0,
        0,
        0,
        None,
        0,
        0,
        200,
    )
    adventure_1.energy_exhausted = 300
    
    yield (
        'Negative energy',
        adventure_1,
        user_stats_0,
        inventory_0,
        [
            loot_accumulation_create(ITEM_ID_PEACH, 20, 45 << 16, 4 << 16),
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 2, 50 << 16, 5 << 16),
        ],
        (
            [
                (LOOT_STATE_LOST_DUE_LOW_ENERGY, ITEM_ID_PEACH, 20),
                (LOOT_STATE_LOST_DUE_LOW_ENERGY, ITEM_ID_STRAWBERRY, 2),
            ],
            0,
        ),
    )
    
    # Not enough energy
    adventure_2 = adventure_create(
        user_id_0,
        9999,
        0,
        0,
        0,
        None,
        0,
        0,
        200,
    )
    adventure_2.energy_exhausted = 100
    
    inventory_3 = Inventory(
        user_id_0,
    )
    
    yield (
        'Not enough energy',
        adventure_2,
        user_stats_0,
        inventory_3,
        [
            loot_accumulation_create(ITEM_ID_PEACH, 20, 45 << 16, 8 << 16),
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 2, 50 << 16, 10 << 16),
        ],
        (
            [
                (LOOT_STATE_LOST_DUE_LOW_ENERGY, ITEM_ID_PEACH, 8),
                (LOOT_STATE_LOST_DUE_LOW_ENERGY, ITEM_ID_STRAWBERRY, 2),
                (LOOT_STATE_SUCCESS, ITEM_ID_PEACH, 12),
            ],
            100,
        ),
    )
    
    # Negative inventory
    inventory_1 = Inventory(
        user_id_0,
    )
    inventory_available = user_stats_calculate(user_stats_0).extra_inventory - inventory_1.weight
    inventory_1.modify_item_amount(item_strawberry, (inventory_available + 100) // item_strawberry.weight)
    
    yield (
        'Negative inventory',
        adventure_0,
        user_stats_0,
        inventory_1,
        [
            loot_accumulation_create(ITEM_ID_PEACH, 4, 225 << 16, 20 << 16),
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 2, 50 << 16, 5 << 16),
        ],
        (
            [
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_PEACH, 4),
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_STRAWBERRY, 2),
            ],
            0,
        ),
    )
    
    # Not enough inventory
    inventory_2 = Inventory(
        user_id_0,
    )
    inventory_available = user_stats_calculate(user_stats_0).extra_inventory - inventory_2.weight
    inventory_2.modify_item_amount(item_strawberry, (inventory_available - 500) // item_strawberry.weight)
    
    yield (
        'Not enough inventory',
        adventure_0,
        user_stats_0,
        inventory_2,
        [
            loot_accumulation_create(ITEM_ID_PEACH, 4, 900, 40 << 16),
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 2, 50 << 16, 10 << 16),
        ],
        (
            [
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_PEACH, 2),
                (LOOT_STATE_SUCCESS, ITEM_ID_PEACH, 2),
                (LOOT_STATE_SUCCESS, ITEM_ID_STRAWBERRY, 2),
            ],
            200,
        ),
    )
    
    # Ordering matters
    # all items pass
    
    inventory_4 = Inventory(
        user_id_0,
    )
    inventory_4.modify_item_amount(item_strawberry, (inventory_available - 500) // item_strawberry.weight)
    
    yield (
        'Ordering matters',
        adventure_0,
        user_stats_0,
        inventory_4,
        [
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 100, 1 << 16, 1 << 16),
            loot_accumulation_create(ITEM_ID_RULER, 1, 1 << 16, 1 << 16),
        ],
        (
            [
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_STRAWBERRY, 76),
                (LOOT_STATE_SUCCESS, ITEM_ID_STRAWBERRY, 24),
                (LOOT_STATE_SUCCESS, ITEM_ID_RULER, 1),
            ],
            200,
        ),
    )
    
    # Ensured for butchering.
    
    inventory_5 = Inventory(
        user_id_0,
    )
    
    yield (
        'Ensured for butchering',
        adventure_0,
        user_stats_0,
        inventory_5,
        [
            loot_accumulation_create(ITEM_ID_STRAWBERRY, 100, 1 << 16, 4 << 16),
            loot_accumulation_create(ITEM_ID_HUMAN_BODY, 2, 1 << 16, 1 << 16),
        ],
        (
            [
                (LOOT_STATE_ENSURED_FOR_BUTCHERING, ITEM_ID_HUMAN_BODY, 1),
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_HUMAN_BODY, 1),
                (LOOT_STATE_LOST_DUE_LOW_ENERGY, ITEM_ID_STRAWBERRY, 61),
                (LOOT_STATE_LOST_DUE_FULL_INVENTORY, ITEM_ID_STRAWBERRY, 39),
            ],
            158,
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).named_first().returning_last())
def test__accumulate_looted_items(adventure, user_stats, inventory, loot_accumulations):
    """
    Tests whether ``accumulate_looted_items`` works as intended.
    
    Parameters
    ----------
    adventure : ``Adventure``
    user_stats : ``UserStats``
    inventory : ``Inventory``
    loot_accumulations : ``list<LootAccumulation>``
    
    Returns
    -------
    output : `(list<(int, int, int)>, int)`
        The accumulated looted items and the used energy by it. 
    """
    loot_accumulations = [loot_accumulation_copy(loot_accumulation) for loot_accumulation in loot_accumulations]
    output = accumulate_looted_items(adventure, user_stats, inventory, loot_accumulations)
    vampytest.assert_instance(output, tuple)
    vampytest.assert_eq(len(output), 2)
    
    vampytest.assert_instance(output[0], list)
    for element in output[0]:
        vampytest.assert_instance(element, tuple)
        vampytest.assert_eq(len(element), 3)
        vampytest.assert_instance(element[0], int)
        vampytest.assert_instance(element[1], int)
        vampytest.assert_instance(element[1], int)
    
    vampytest.assert_instance(output[1], int)
    
    return output
