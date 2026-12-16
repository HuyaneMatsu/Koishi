from random import Random

import vampytest

from ...loot_core import option_butcher_create

from ..loot_accumulation_logic import option_amount_get_bell


def _iter_options():
    yield (
        option_butcher_create(True, 1, 1, 100, 8, 10, 11, 13),
        Random(56),
        1 << 16,
        100,
    )
    
    yield (
        option_butcher_create(True, 1, 1, 100, 8, 10, 11, 13),
        Random(56),
        5 << 16,
        100,
    )
    
    yield (
        option_butcher_create(True, 1, 10, 100, 8, 10, 11, 13),
        Random(56),
        1 << 16,
        19,
    )
    
    yield (
        option_butcher_create(True, 1, 2, 100, 8, 10, 11, 13),
        Random(56),
        5 << 16,
        100,
    )
    
    yield (
        option_butcher_create(True, 1, 10, 100, 8, 10, 11, 13),
        Random(18),
        1 << 16,
        6,
    )
    
    yield (
        option_butcher_create(True, 1, 10, 100, 8, 10, 11, 13),
        Random(18),
        5 << 16,
        30,
    )
    
    yield (
        option_butcher_create(False, 1, 10, 100, 8, 10, 11, 13),
        Random(18),
        5 << 16,
        6,
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__option_amount_get_bell(option, random, multiplier):
    output = option_amount_get_bell(option, random, multiplier)
    vampytest.assert_instance(output, int)
    return output
