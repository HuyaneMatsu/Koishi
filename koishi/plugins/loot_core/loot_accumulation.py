__all__ = ('loot_accumulation_create', 'loot_accumulation_copy')

from scarletio import RichType


class LootAccumulation(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Represents the accumulated loot value for an item.
    
    Parameters
    ----------
    amount : `int`
        Accumulated amount.
    
    duration_cost : `int`
        Accumulated duration cost.
    
    item_id : `int`
        The represented item's identifier.
    
    energy_cost : `int`
        Accumulated energy cost.
    """
    __slots__ = ('amount', 'duration_cost', 'item_id', 'energy_cost')


def loot_accumulation_create(item_id, amount, duration_cost, energy_cost):
    """
    Creates a new loot accumulator.
    
    Parameters
    ----------
    item_id : `int`
    amount : `int`
    duration_cost : `int`
    energy_cost : `int`
    
    Returns
    -------
    loot_accumulation : ``LootAccumulation``
    """
    loot_accumulation = object.__new__(LootAccumulation)
    loot_accumulation.item_id = item_id
    loot_accumulation.amount = amount
    loot_accumulation.duration_cost = duration_cost
    loot_accumulation.energy_cost = energy_cost
    return loot_accumulation


def loot_accumulation_copy(loot_accumulation):
    """
    Copies the loot accumulation.
    
    Parameters
    ----------
    loot_accumulation : ``LootAccumulation``
    
    Returns
    -------
    new : `instance<type<loot_accumulation>>`
    """
    new = object.__new__(type(loot_accumulation))
    new.item_id = loot_accumulation.item_id
    new.amount = loot_accumulation.amount
    new.duration_cost = loot_accumulation.duration_cost
    new.energy_cost = loot_accumulation.energy_cost
    return new
