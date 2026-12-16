import vampytest

from random import Random

from ..loot_accumulation import loot_accumulation_create
from ..loot_accumulation_logic import accumulate_loot_loot
from ..options import option_loot_create


def _iter_options():
    # no loot
    yield (
        None,
        Random(255),
        1 << 16,
        [],
    )
    
    # 1 loot with hit -> increase duration
    yield (
        (
            option_loot_create(False, 1, 1, False, 10, 20, 9999, 100, 20, 10, 2),
        ),
        Random(23),
        1 << 16,
        [
            loot_accumulation_create(9999, 19, 1655646, 165564),
        ],
    )
    
    # With multiplier
    yield (
        (
            option_loot_create(False, 1, 1, False, 10, 20, 9999, 100, 20, 10, 2),
        ),
        Random(23),
        2 << 16,
        [
            loot_accumulation_create(9999, 19, 827823, 82782),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__accumulate_loot_loot(loot, random, multiplier):
    """
    tests whether ``accumulate_loot_loot`` works as intended.
    
    Parameters
    ----------
    loot : ``None | tuple<OptionLoot>``
        Loot options.
    
    random : `random.Random`
        Random number generator to use.
    
    multiplier : `int`
        Multiplier of the user for this given action.
    
    Returns
    -------
    output : ``list<LootAccumulation>``
    """
    accumulations = []
    accumulate_loot_loot(loot, accumulations, random, multiplier)
    return accumulations
