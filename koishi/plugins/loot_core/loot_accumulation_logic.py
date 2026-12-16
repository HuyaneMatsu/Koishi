__all__ = ('accumulate_battle_loot', 'accumulate_loot_loot', 'accumulate_butcher_loot')

from math import floor, ceil

from .loot_accumulation import loot_accumulation_create


def option_amount_get_even(option, random, multiplier):
    """
    Gets amount for even distribution.
    
    Parameters
    ----------
    option : ``OptionBase``
        Option to use.
    
    random : `random.Random`
        Random number generator to use.
    
    multiplier : `int`
        Multiplier of the user for this given action.
    
    Returns
    -------
    amount : `int`
    """
    chance_in = option.chance_in
    chance_out = option.chance_out
    
    if (
        (chance_in != chance_out) and
        (
            chance_out * floor(random.random() * (1 << 16))
            >=
            chance_in * (multiplier if option.chance_scaling_enabled else 1 << 16)
        )
    ):
        amount = 0
    
    else:
        amount_partial = (option.amount_base << 16)
        amount_interval = option.amount_interval
        if amount_interval:
            amount_partial += floor(random.random() * (1 << 16)) * amount_interval
        
        amount = (amount_partial * (multiplier if option.amount_scaling_enabled else 1 << 16) + (1 << 31)) >> 32
    
    return amount


def option_amount_get_bell(option, random, multiplier):
    """
    Gets amount for bell distribution
    
    Parameters
    ----------
    option : ``tuple<OptionButcher>``
        Option  for butchering.
    
    random : `random.Random`
        Random number generator to use.
    
    multiplier : `int`
        Chance multiplier of the user.
    
    Returns
    -------
    amount : `int`
    """
    chance_in = option.chance_in
    chance_out = option.chance_out
    if chance_in == chance_out:
        amount_multiplier = 1 << 32
    else:
        amount_multiplier = (chance_in << 17) // chance_out
        if option.chance_scaling_enabled:
            amount_multiplier = (amount_multiplier * multiplier) >> 16
        
        position = random.random() * 2.0 - 1.0
        negative = position < 0.0
        
        position *= position
        
        if negative:
            position = -position
        
        position = ceil(position * (1 << 15)) + (1 << 15)
        
        if amount_multiplier >= 1 << 16:
            amount_multiplier *= position
            if amount_multiplier > 1 << 32:
                amount_multiplier = 1 << 32
        elif ceil(random.random() * (1 << 16)) > amount_multiplier:
            amount_multiplier *= position
        else:
            amount_multiplier = position << 16
    
    return (option.amount_base * amount_multiplier + (1 << 31)) >> 32


def accumulate_loot_loot(loot, accumulations, random, multiplier):
    """
    Sums the durations of looting, adding the result the accumulated one.
    
    Parameters
    ----------
    loot : ``None | tuple<OptionLoot>``
    accumulations : ``list<LootAccumulation>``
    random : `random.Random`
    multiplier : `int`
    """
    if (loot is None):
        return
    
    for option in loot:
        amount = option_amount_get_even(option, random, multiplier)
        if not amount:
            continue
        
        duration_cost = (option.duration_cost_flat + (amount * option.duration_cost_scaling) << 32) // (amount * multiplier)
        energy_cost = ((option.energy_cost_flat + (amount * option.energy_cost_scaling) << 32)) // (amount * multiplier)
        
        accumulations.append(loot_accumulation_create(option.item_id, amount, duration_cost, energy_cost))
        continue


def accumulate_battle_loot(battle, accumulations, random, multiplier):
    """
    Sums the durations of the battles, adding the result the accumulated one.
    
    Parameters
    ----------
    battle : ``None | tuple<OptionBattle>``
    accumulations : ``list<LootAccumulation>``
    random : `random.Random`
    multiplier : `int`
    """
    if (battle is None):
        return
    
    for option in battle:
        amount = option_amount_get_even(option, random, multiplier)
        if not amount:
            continue
        
        for _ in range(amount):
             accumulate_loot_loot(option.loot, accumulations, random, multiplier)


def accumulate_butcher_loot(butcher, accumulations, random, multiplier):
    """
    Sums the durations of the battles, adding the result the accumulated one.
    
    Parameters
    ----------
    butcher : ``None | tuple<OptionButcher>``
    accumulations : ``list<LootAccumulation>``
    random : `random.Random`
    multiplier : `int`
    """
    if butcher is None:
        return
    
    for option in butcher:
        amount = option_amount_get_bell(option, random, multiplier)
        energy_cost = ((
            option.energy_cost_flat +
            amount * option.energy_cost_scaling_success +
            (option.amount_base - amount) * option.energy_cost_scaling_failure
        ) << 32) // multiplier
        if amount:
            energy_cost //= amount
        
        accumulations.append(loot_accumulation_create(option.item_id, amount, 0, energy_cost))
        continue
