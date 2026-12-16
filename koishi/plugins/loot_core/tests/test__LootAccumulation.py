import vampytest

from ..loot_accumulation import LootAccumulation, loot_accumulation_create, loot_accumulation_copy


def assert_loot_accumulation_fields_set(loot_accumulation):
    vampytest.assert_instance(loot_accumulation, LootAccumulation)
    vampytest.assert_instance(loot_accumulation.item_id, int)
    vampytest.assert_instance(loot_accumulation.amount, int)
    vampytest.assert_instance(loot_accumulation.duration_cost, int)
    vampytest.assert_instance(loot_accumulation.energy_cost, int)


def test__loot_accumulation_create():
    item_id = 63
    amount = 5
    duration_cost = 720
    energy_cost = 60
    
    loot_accumulation = loot_accumulation_create(
        item_id,
        amount,
        duration_cost,
        energy_cost,
    )
    
    assert_loot_accumulation_fields_set(loot_accumulation)
    
    vampytest.assert_eq(loot_accumulation.item_id, item_id)
    vampytest.assert_eq(loot_accumulation.amount, amount)
    vampytest.assert_eq(loot_accumulation.duration_cost, duration_cost)
    vampytest.assert_eq(loot_accumulation.energy_cost, energy_cost)


def test__loot_accumulation_copy():
    item_id = 63
    amount = 5
    duration_cost = 720
    energy_cost = 60
    
    loot_accumulation = loot_accumulation_create(
        item_id,
        amount,
        duration_cost,
        energy_cost,
    )
    
    copy = loot_accumulation_copy(loot_accumulation)
    
    assert_loot_accumulation_fields_set(copy)
    
    vampytest.assert_eq(copy, loot_accumulation)
