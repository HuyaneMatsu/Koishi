__all__ = (
    'can_cancel_adventure_after', 'can_cancel_adventure_any', 'can_cancel_adventure_now', 'get_action_type_multiplier',
    'recovery_duration_seconds_get', 'recovery_duration_seconds_get_of_energy_cost',
    'travel_duration_seconds_get',
)

from math import ceil, floor, log
from sys import modules

from scarletio import copy_docs

from ...item_core import (
    ITEM_FLAG_BUTCHERABLE, ITEM_FLAG_COSTUME, ITEM_FLAG_HEAD, ITEM_FLAG_SPECIES, ITEM_FLAG_WEAPON, get_item,
    ITEM_FLAG_BUTCHERABLE_AUTO_BUTCHER_ALLOWED, ITEM_FLAG_BUTCHERABLE_AUTO_BUTCHER_TARGET
)
from ...loot_core import accumulate_battle_loot, accumulate_loot_loot
from ...user_stats_core import user_stats_calculate

from ..action import (
    ACTION_TYPE_BUTCHERING, ACTION_TYPE_ENCOUNTER, ACTION_TYPE_FISHING, ACTION_TYPE_FORAGING, ACTION_TYPE_GARDENING,
    ACTION_TYPE_HUNT, ACTION_TYPE_TRAP
)
from ..adventure import (
    ADVENTURE_STATE_ACTIONING, ADVENTURE_STATE_ACTIONING_CANCEL_AFTER, ADVENTURE_STATE_DEPARTING,
    LOOT_STATE_LOST_DUE_FULL_INVENTORY, LOOT_STATE_LOST_DUE_LOW_ENERGY, LOOT_STATE_SUCCESS,
    LOOT_STATE_ENSURED_FOR_BUTCHERING
)
from ..auto_cancellation import check_auto_cancellation_conditions
from ..constants import (
    ACTIONS, AUTO_CANCELLATIONS, DISTANCE_DEFAULT, LOCATIONS, RECOVERY_DURATION_BY_LOST_ENERGY,
    RECOVERY_DURATION_BY_LOST_HEALTH, RECOVERY_DURATION_MULTIPLIER_FATALITY, TARGETS, TEST_MODE_DURATION_DIVIDER,
)
from ..return_ import RETURN_ID_BEFORE

from config import MARISA_MODE


ITEM_FLAG_EQUIPMENT = ITEM_FLAG_COSTUME | ITEM_FLAG_HEAD | ITEM_FLAG_SPECIES | ITEM_FLAG_WEAPON


def accumulate_action_loot(action, random, multiplier):
    """
    Accumulates the loot for the given action.
    
    Parameters
    ----------
    action : ``Action``
    random : `random.Random`
    multiplier : `int`
    
    Returns
    -------
    loot_accumulations : ``list<LootAccumulation>``
    """
    loot_accumulations = []
    accumulate_battle_loot(action.battle, loot_accumulations, random, multiplier)
    accumulate_loot_loot(action.loot, loot_accumulations, random, multiplier)
    return loot_accumulations


def travel_duration_seconds_get(adventure, user_stats):
    """
    Gets how long traveling to the target location takes.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure to update.
    
    user_stats : ``UserStats``
        The user's stats.
    
    Returns
    -------
    duration : `int`
    """
    try:
        location = LOCATIONS[adventure.location_id]
    except KeyError:
        distance = DISTANCE_DEFAULT
    else:
        distance = location.distance
    
    extra_movement = user_stats_calculate(user_stats).extra_movement
    duration = distance * 1000
    if extra_movement:
        duration //= extra_movement
    else:
        duration *= 10
    
    return duration


def action_duration_seconds_get(base_duration, random, loot_accumulations, multiplier):
    """
    Gets duration till action occurrence.
    
    Parameters
    ----------
    base_duration : `int`
    random : `random.Random`
    loot_accumulations : ``list<LootAccumulation>``
    multiplier : `int`
    
    Returns
    -------
    duration : `int`
    """
    # Set the required duration between 0.5 - 1.5 times of the action's duration.
    duration_seconds = (ceil((base_duration >> 1) + ceil(random.random() * base_duration)) << 32) // multiplier
    duration_seconds = sum(
        (loot_accumulation.duration_cost * loot_accumulation.amount for loot_accumulation in loot_accumulations),
        duration_seconds,
    )
    duration_seconds = (duration_seconds + (1 << 15)) >> 16
    return duration_seconds


def get_action_type_multiplier(action_type, user_stats):
    """
    Gets multiplier for the given action type.
    
    Parameters
    ----------
    action_type : `int`
        The action's type.
    
    user_stats : ``UserStats``
        The user's stats.
    
    Returns
    -------
    multiplier : `int`
    """
    user_stats_calculated = user_stats_calculate(user_stats)
    if action_type == ACTION_TYPE_GARDENING:
        stat = user_stats_calculated.extra_gardening
    
    elif action_type == ACTION_TYPE_FORAGING:
        stat = user_stats_calculated.extra_foraging
    
    elif action_type == ACTION_TYPE_BUTCHERING:
        stat = user_stats_calculated.extra_butchering
    
    elif action_type == ACTION_TYPE_FISHING:
        stat = user_stats_calculated.extra_fishing
    
    elif action_type == ACTION_TYPE_ENCOUNTER:
        # This one gets no special treatment.
        stat = 10
    
    elif action_type == ACTION_TYPE_HUNT:
        stat = user_stats_calculated.extra_hunting
    
    elif action_type == ACTION_TYPE_TRAP:
        stat = user_stats_calculated.extra_movement // 80
    
    else:
        stat = 10
    
    if stat > 1:
        multiplier = floor(log(stat) * 28462)
    elif stat == 1:
        multiplier = 9830
    else:
        multiplier = 3277
    
    return multiplier


def action_get(adventure, random):
    """
    Gets action for adventure stepping.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure to update.
    
    random : `random.Random`
        Random number generator to use.
    
    Returns
    -------
    action : ``None | Action``
    """
    try:
        target = TARGETS[adventure.target_id]
    except KeyError:
        return
    
    action_ids = target.action_ids
    action_count = len(action_ids)
    if not action_count:
        return
    
    if action_count == 1:
        action_id = action_ids[0]
        try:
            action = ACTIONS[action_id]
        except KeyError:
            return
    
    else:
        actions = []
        for action_id in action_ids:
            try:
                action = ACTIONS[action_id]
            except KeyError:
                return
            
            actions.append(action)
        
        action_location = floor(random.random() * sum(action.weight for action in actions))
        for action in actions:
            action_location -= action.weight
            if action_location < 0:
                break
    
    return action


def accumulate_looted_items(adventure, user_stats, inventory, loot_accumulations):
    """
    Accumulates how much items the user looted.
    
    Parameters
    ----------
    adventure : ``Adventure``
        Adventure in context.
    
    user_stats : ``UserStats``
        The user's stats.
    
    inventory : ``Inventory``
        The user's inventory.
    
    loot_accumulations : ``list<LootAccumulation>``
        Accumulated loot from the action.
    
    Returns
    -------
    looted_items_and_energy_exhausted : `(list<(int, int, int)>, int)`
        The accumulated looted items and the used energy by it. 
    """
    looted_items = []
    
    while True:
        # Short path for no loot.
        if not loot_accumulations:
            energy_exhausted = 0
            break
        
        # Short path for no inventory.
        energy_available = adventure.energy_initial - adventure.energy_exhausted
        if energy_available <= 0:
            energy_exhausted = 0
            
            for loot_accumulation in loot_accumulations:
                looted_items.append((
                    LOOT_STATE_LOST_DUE_LOW_ENERGY, loot_accumulation.item_id, loot_accumulation.amount
                ))
                loot_accumulation.amount = 0
            break
        
        # Short path if we are out of inventory.
        inventory_available = user_stats_calculate(user_stats).extra_inventory - inventory.weight
        if inventory_available <= 0:
            for loot_accumulation in loot_accumulations:
                looted_items.append(
                    (LOOT_STATE_LOST_DUE_FULL_INVENTORY, loot_accumulation.item_id, loot_accumulation.amount)
                )
                loot_accumulation.amount = 0
            energy_exhausted = 0
            break
        
        # Short path we have enough inventory and energy.
        
        total_inventory_required = sum(
            get_item(loot_accumulation.item_id).weight * loot_accumulation.amount
            for loot_accumulation in loot_accumulations
        )
        total_energy_required = sum(
            loot_accumulation.energy_cost * loot_accumulation.amount for loot_accumulation in loot_accumulations
        ) >> 16
        if (inventory_available >= total_inventory_required) and (energy_available >= total_energy_required):
            energy_exhausted = total_energy_required
            break
        
        # We have either too low energy or inventory.
        ordering = []
        
        for index in range(len(loot_accumulations)):
            loot_accumulation = loot_accumulations[index]
            
            # If something is at 0, we can ignore. I am not fully sure howe we should handle this case,
            # Since these loots can still hold duration & energy cost in them. (Only fur butchering right now)
            if not loot_accumulation.amount:
                continue
            
            item = get_item(loot_accumulation.item_id)
            flags = item.flags
            if flags & ITEM_FLAG_EQUIPMENT:
                weight_flag = 1
            elif flags & ITEM_FLAG_BUTCHERABLE_AUTO_BUTCHER_ALLOWED:
                weight_flag = 2
            elif flags & ITEM_FLAG_BUTCHERABLE:
                weight_flag = 3
            else:
                weight_flag = 4
            
            weight_worth = (item.value << 16) // ((loot_accumulation.energy_cost + 1) * (item.weight + 1))
            ordering.append((weight_flag << 48) | (weight_worth << 16) | index)
        
        ordering.sort()
        energy_available_fraction = energy_available << 16
        
        allocated_energy_fraction = 0
        
        for key in ordering:
            index = key & 0xffff
            loot_accumulation = loot_accumulations[index]
            item = get_item(loot_accumulation.item_id)
            
            amount = loot_accumulation.amount
            for step in range(2):
                if step:
                    unit_available = inventory_available
                    unit_cost = item.weight
                else:
                    unit_available = energy_available_fraction
                    unit_cost = loot_accumulation.energy_cost
                
                unit_cost_total = (amount * unit_cost)
                all_taken = unit_cost_total <= unit_available
                if all_taken:
                    unit_available -= unit_cost_total
                else:
                    takable = unit_available // unit_cost
                    dropped = amount - takable
                    if takable:
                        unit_available -= takable * unit_cost
                
                # Restore the counters.
                if step:
                    inventory_available = unit_available
                else:
                    energy_available_fraction = unit_available
                
                if all_taken:
                    continue
                
                # Special case when we are dropping butcherable.
                while True:
                    if (not step) or (not dropped) or (not item.flags & ITEM_FLAG_BUTCHERABLE_AUTO_BUTCHER_ALLOWED):
                        break
                    
                    if any((element[0] == LOOT_STATE_ENSURED_FOR_BUTCHERING) for element in looted_items):
                        break
                    
                    options_butcher = item.options_butcher
                    if (options_butcher is None):
                        break
                    
                    could_take_any = False
                    butcher_upper_required_energy_fraction = 0
                    butcher_upper_required_inventory = 0
                    
                    butcher_multiplier = get_action_type_multiplier(ACTION_TYPE_BUTCHERING, user_stats)
                    
                    for option_butcher in options_butcher:
                        butchered_item_result = get_item(option_butcher.item_id)
                        if not (butchered_item_result.flags & ITEM_FLAG_BUTCHERABLE_AUTO_BUTCHER_TARGET):
                            continue
                        
                        butcher_energy_cost_lower = ((
                            option_butcher.energy_cost_flat + max(
                                option_butcher.energy_cost_scaling_success, option_butcher.energy_cost_scaling_failure
                            )
                        ) << 32) // butcher_multiplier
                        butcher_weight_lower = butchered_item_result.weight
                        
                        if (
                            (not could_take_any) and
                            (butcher_energy_cost_lower <= energy_available_fraction) and
                            (butcher_weight_lower <= unit_available)
                        ):
                            could_take_any = True
                        
                        butcher_amount = option_butcher.amount_base
                        butcher_upper_required_energy_fraction += ((
                            option_butcher.energy_cost_flat + butcher_amount * max(
                                option_butcher.energy_cost_scaling_success, option_butcher.energy_cost_scaling_failure
                            )
                        ) << 32) // butcher_multiplier
                        butcher_upper_required_inventory += butcher_amount * butchered_item_result.weight
                        continue
                    
                    if not could_take_any:
                        break
                    
                    energy_nyan = ((energy_available_fraction << 16) // butcher_upper_required_energy_fraction)
                    inventory_nyan = ((inventory_available << 16) // butcher_upper_required_inventory)
                    if energy_nyan < inventory_nyan:
                        energy_requirement_fraction = energy_available_fraction
                        inventory_requirement = (butcher_upper_required_inventory * energy_nyan) >> 16
                    else:
                        energy_requirement_fraction = (butcher_upper_required_energy_fraction * inventory_nyan) >> 16
                        inventory_requirement = inventory_available
                    
                    energy_available_fraction -= energy_requirement_fraction
                    allocated_energy_fraction += energy_requirement_fraction
                    inventory_available -= inventory_requirement
                    
                    dropped -= 1
                    looted_items.append((LOOT_STATE_ENSURED_FOR_BUTCHERING, loot_accumulation.item_id, 1))
                    break
                
                if dropped:
                    looted_items.append((
                        (LOOT_STATE_LOST_DUE_FULL_INVENTORY if step else LOOT_STATE_LOST_DUE_LOW_ENERGY),
                        loot_accumulation.item_id,
                        dropped,
                    ))
                
                # If we zeroed it, we can skip the next step if any.
                amount = takable
                if not amount:
                    break
                
                continue
            
            loot_accumulation.amount = amount
            continue
        
        # Even if we did not use up all the energy, claim it happened, so next time we take a short path.
        # Except if we are butchering next step.
        energy_exhausted = energy_available
        if allocated_energy_fraction:
            energy_exhausted = energy_exhausted - ((energy_available_fraction + allocated_energy_fraction) >> 16)
        break
    
    # Pick up everything that was not dropped.
    for loot_accumulation in loot_accumulations:
        amount = loot_accumulation.amount
        if not amount:
            continue
        
        looted_items.append((LOOT_STATE_SUCCESS, loot_accumulation.item_id, loot_accumulation.amount))
        inventory.modify_item_amount(get_item(loot_accumulation.item_id), loot_accumulation.amount)
        continue
    
    return looted_items, energy_exhausted


def should_cancel_adventure(
    adventure,
    user_stats,
    inventory,
    now_seconds,
    action_duration_seconds,
    travel_duration_seconds,
    looted_items,
):
    """
    Gets whether the adventure should be cancelled.
    
    Parameters
    ----------
    adventure : ``Adventure``
        Adventure in context.
    
    user_stats : ``UserStats``
        The user's stats.
    
    inventory : ``Inventory``
        The user's inventory.
    
    now_seconds : `int`
        The current time in seconds.
    
    action_duration_seconds : `int`
        How much is the duration till the next occurrence.
    
    travel_duration_seconds : `int`
        The duration to travel back.
    
    looted_items : `list<(int, int, int)>`
        A list of tuple of 3 elements: loot state, item id and given amount.
    
    Returns
    -------
    should_cancel : `bool`
    """
    # If the adventure's goal is reached, return.
    goal_listing = adventure.goal_listing
    if (goal_listing is not None) and any(goal.behaviour.check(goal.configuration, adventure) for goal in goal_listing):
        return True
    
    # If we are out of time, we always return.
    available_duration_seconds = adventure.initial_duration_seconds - (now_seconds - adventure.created_at)
    if available_duration_seconds <= 0:
        return True
    
    # If we want to return before timeout, then we also add the next occurrence time to it.
    if adventure.return_id == RETURN_ID_BEFORE:
        added_duration_seconds = action_duration_seconds
    else:
        added_duration_seconds = 0
    
    if available_duration_seconds < (added_duration_seconds + travel_duration_seconds):
        return True
    
    # Check whether we should auto cancel the adventure.
    try:
        auto_cancellation = AUTO_CANCELLATIONS[adventure.auto_cancellation_id]
    except KeyError:
        pass
    else:
        cancelled = check_auto_cancellation_conditions(
            auto_cancellation,
            user_stats_calculate(user_stats).extra_inventory,
            inventory.weight,
            adventure.health_initial,
            adventure.health_exhausted,
            adventure.energy_initial,
            adventure.energy_exhausted,
            looted_items,
        )
        if cancelled:
            return True
    
    # No more conditions
    return False


def recovery_duration_seconds_get(adventure):
    """
    Gets the duration till the user recovery from its adventure.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure the user finished.
    
    Returns
    -------
    duration : `int`
    """
    health_exhausted = adventure.health_exhausted
    energy_exhausted = adventure.energy_exhausted
    
    duration_seconds = (
        health_exhausted * RECOVERY_DURATION_BY_LOST_HEALTH + energy_exhausted * RECOVERY_DURATION_BY_LOST_ENERGY
    )
    if health_exhausted >= adventure.health_initial:
        duration_seconds *= RECOVERY_DURATION_MULTIPLIER_FATALITY
    
    return duration_seconds


def recovery_duration_seconds_get_of_energy_cost(energy_exhausted):
    """
    Gets the duration till the user recovery using energy.
    
    Parameters
    ----------
    energy_exhausted : `int`
        The amount of used energy.
    
    Returns
    -------
    duration : `int`
    """
    return energy_exhausted * RECOVERY_DURATION_BY_LOST_ENERGY


def can_cancel_adventure_now(adventure):
    """
    Returns whether the adventure can be cancelled immediately.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure to check.
    
    Returns
    -------
    can_cancel : `bool`
    """
    return adventure.state in (
        ADVENTURE_STATE_ACTIONING,
        ADVENTURE_STATE_ACTIONING_CANCEL_AFTER,
        ADVENTURE_STATE_DEPARTING,
    )


def can_cancel_adventure_after(adventure):
    """
    Returns whether the adventure can be cancelled after the next action.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure to check.
    
    Returns
    -------
    can_cancel : `bool`
    """
    return adventure.state == ADVENTURE_STATE_ACTIONING


def can_cancel_adventure_any(adventure):
    """
    Returns whether the adventure can be cancelled in any ways.
    
    Parameters
    ----------
    adventure : ``Adventure``
        The adventure to check.
    
    Returns
    -------
    can_cancel : `bool`
    """
    return adventure.state in (
        ADVENTURE_STATE_ACTIONING,
        ADVENTURE_STATE_ACTIONING_CANCEL_AFTER,
        ADVENTURE_STATE_DEPARTING,
    )
    


# Reduce the durations if the plugin is ran in test mode.
if MARISA_MODE and ('vampytest' not in modules):
    _travel_duration_seconds_get = travel_duration_seconds_get
    
    @copy_docs(travel_duration_seconds_get)
    def travel_duration_seconds_get(adventure, user_stats):
        return _travel_duration_seconds_get(adventure, user_stats) // TEST_MODE_DURATION_DIVIDER
    
    
    _action_duration_seconds_get = action_duration_seconds_get
    
    @copy_docs(action_duration_seconds_get)
    def action_duration_seconds_get(base_duration, random, loot_accumulations, multiplier):
        return _action_duration_seconds_get(
            base_duration, random, loot_accumulations, multiplier
        ) // TEST_MODE_DURATION_DIVIDER
    
    
    _recovery_duration_seconds_get = recovery_duration_seconds_get
    
    @copy_docs(recovery_duration_seconds_get)
    def recovery_duration_seconds_get(adventure):
        return _recovery_duration_seconds_get(adventure) // TEST_MODE_DURATION_DIVIDER
    
    _recovery_duration_seconds_get_of_energy_cost = recovery_duration_seconds_get_of_energy_cost
    
    @copy_docs(recovery_duration_seconds_get_of_energy_cost)
    def recovery_duration_seconds_get_of_energy_cost(energy_exhausted):
        return _recovery_duration_seconds_get_of_energy_cost(energy_exhausted) // TEST_MODE_DURATION_DIVIDER
