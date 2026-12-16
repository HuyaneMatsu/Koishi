from random import Random

import vampytest

from ..loot_accumulation import loot_accumulation_create
from ..loot_accumulation_logic import accumulate_battle_loot
from ..options import option_battle_create, option_loot_create


def _iter_options():
    # no loot
    yield (
        None,
        Random(255),
        1 << 16,
        [],
    )
    
    # 1 battle that is always selected (x2 enemy), but no loot -> duration stays
    yield (
        (
            option_battle_create(
                False,
                1,
                1,
                True,
                1,
                2,
                999,
                None,
            ),
        ),
        Random(23),
        1 << 16,
        [],
    )
    
    # 1 battle that is always selected (x2 enemy), with always loot -> duration changes
    
    yield (
        (
            option_battle_create(
                False,
                1,
                1,
                True,
                1,
                2,
                999,
                (
                    option_loot_create(False, 1, 1, False, 10, 20, 9999, 100, 20, 10, 2),
                ),
            ),
        ),
        Random(27),
        1 << 16,
        [
            loot_accumulation_create(9999, 17, 1696225, 169622),
            loot_accumulation_create(9999, 20, 1638400, 163840),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__accumulate_battle_loot(battle, random, multiplier):
    """
    tests whether ``accumulate_battle_loot`` works as intended.
    
    Parameters
    ----------
    battle : ``None | tuple<OptionBattle>``
        Battle options.
    
    random : `random.Random`
        Random number generator to use.
    
    multiplier : `int`
        Multiplier of the user for this given action.
    
    Returns
    -------
    output : ``list<LootAccumulation>``
    """
    accumulations = []
    accumulate_battle_loot(battle, accumulations, random, multiplier)
    return accumulations
