from random import Random

import vampytest

from ....loot_core.loot_accumulation import loot_accumulation_create

from ..helpers import action_duration_seconds_get


def _iter_options():
    yield (
        1000,
        Random(188),
        [
            loot_accumulation_create(9999, 16, 105 << 14, 21 << 13),
        ],
        5 << 14,
        1452,
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__action_duration_seconds_get(base_duration, random, loot_accumulations, multiplier):
    """
    Tests whether ``action_duration_seconds_get`` works as intended.
    
    Parameters
    ----------
    base_duration : `int`
        The action's base duration.
    
    random : `random.Random`
        Random number generator to use.
    
    loot_accumulations : ``list<LootAccumulation>``
        Accumulated loot from the action.
    
    multiplier : `int`
        Multiplier of the user for this given action.
    
    Returns
    -------
    output : `int`
    """
    output = action_duration_seconds_get(base_duration, random, loot_accumulations, multiplier)
    vampytest.assert_instance(output, int)
    return output
