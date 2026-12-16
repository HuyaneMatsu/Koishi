import vampytest

from random import Random

from ..loot_accumulation_logic import option_amount_get_even
from ..options import option_base_create


def _iter_options():
    yield (
        '100% chance hit',
        option_base_create(
            False,
            1,
            1,
            False,
            10,
            20,
        ),
        Random(255),
        2 << 16,
        11,
    )
    
    yield (
        '100% chance hit with multiplier',
        option_base_create(
            False,
            1,
            1,
            True,
            10,
            20,
        ),
        Random(255),
        2 << 16,
        21,
    )
    
    yield (
        '90% chance miss',
        option_base_create(
            False,
            9,
            10,
            False,
            10,
            20,
        ),
        Random(22),
        2 << 16,
        0,
    )
    
    yield (
        '50% chance, miss.',
        option_base_create(
            False,
            1,
            2,
            False,
            10,
            20,
        ),
        Random(48),
        2 << 16,
        0,
    )
    
    yield (
        '50% chance, hit due to multiplier.',
        option_base_create(
            True,
            1,
            2,
            False,
            10,
            20,
        ),
        Random(48),
        2 << 16,
        11,
    )
    
    yield (
        '50% chance, hit',
        option_base_create(
            False,
            1,
            2,
            False,
            10,
            20,
        ),
        Random(49),
        2 << 16,
        14,
    )


@vampytest._(vampytest.call_from(_iter_options()).named_first().returning_last())
def test__option_amount_get_even(option, random, multiplier):
    output = option_amount_get_even(option, random, multiplier)
    vampytest.assert_instance(output, int)
    return output
