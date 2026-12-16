import vampytest

from ...loot_core import option_butcher_create

from ..logic_butcher import butcher_estimate_loot_chance_and_amounts


def _iter_options():
    item_id_0 = 10
    item_id_1 = 12
    item_id_2 = 14
    
    yield (
        '100 % chance, scaling, single option; no multiplier',
        (
            option_butcher_create(True, 1, 1, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_0, 65536, 100),
        ],
    )
    
    yield (
        '50 % chance, scaling, single option; no multiplier',
        (
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_0, 32768, 100),
        ],
    )
    
    yield (
        '100 % chance, scaling, single option; with multiplier',
        (
            option_butcher_create(True, 1, 1, 100, item_id_0, 10, 11, 13),
        ),
        3 << 15,
        [
            (item_id_0, 1 << 16, 100),
        ],
    )
    
    yield (
        '50 % chance, scaling, single option; with multiplier',
        (
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 15,
        [
            (item_id_0, 43691, 100),
        ],
    )
    
    yield (
        '50 % chance, scaling, single option; with over multiplier',
        (
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 16,
        [
            (item_id_0, 54613, 100),
        ],
    )
    
    yield (
        '50 % chance, no scaling, single option; with multiplier',
        (
            option_butcher_create(False, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 15,
        [
            (item_id_0, 1 << 15, 100),
        ],
    )
    
    yield (
        '100 % chance, scaling, multiple option, same item; no multiplier',
        (
            option_butcher_create(True, 1, 1, 300, item_id_0, 8, 13, 15),
            option_butcher_create(True, 1, 1, 200, item_id_0, 9, 12, 14),
            option_butcher_create(True, 1, 1, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_0, 65536, 600),
        ],
    )
    
    yield (
        'mixed chance, scaling, multiple option, same item; no multiplier',
        (
            option_butcher_create(True, 1, 6, 300, item_id_0, 8, 13, 15),
            option_butcher_create(True, 1, 4, 200, item_id_0, 9, 12, 14),
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_0, 22754, 600),
        ],
    )
    
    yield (
        'mixed chance, scaling, multiple option, same item; with multiplier',
        (
            option_butcher_create(True, 1, 6, 300, item_id_0, 8, 13, 15),
            option_butcher_create(True, 1, 4, 200, item_id_0, 9, 12, 14),
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 15,
        [
            (item_id_0, 29808, 600),
        ],
    )
    
    yield (
        'mixed chance, scaling, multiple option, same item; with over multiplier',
        (
            option_butcher_create(True, 1, 6, 300, item_id_0, 8, 13, 15),
            option_butcher_create(True, 1, 4, 200, item_id_0, 9, 12, 14),
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 16,
        [
            (item_id_0, 40049, 600),
        ],
    )
    
    yield (
        '100 % chance, scaling, multiple option; no multiplier',
        (
            option_butcher_create(True, 1, 1, 60, item_id_2, 8, 13, 15),
            option_butcher_create(True, 1, 1, 80, item_id_1, 9, 12, 14),
            option_butcher_create(True, 1, 1, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_2, 1 << 16, 60),
            (item_id_1, 1 << 16, 80),
            (item_id_0, 1 << 16, 100),
        ],
    )
    
    yield (
        'Different % chances, scaling, multiple option; no multiplier',
        (
            option_butcher_create(True, 1, 8, 60, item_id_2, 8, 13, 15),
            option_butcher_create(True, 1, 4, 80, item_id_1, 9, 12, 14),
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        1 << 16,
        [
            (item_id_2, 14336, 60),
            (item_id_1, 24576, 80),
            (item_id_0, 1 << 15, 100),
        ],
    )
    
    yield (
        'Different % chances, scaling, multiple option, same repeated; with multiplier',
        (
            option_butcher_create(True, 1, 8, 50, item_id_0, 8, 13, 15),
            option_butcher_create(True, 1, 4, 80, item_id_1, 9, 12, 14),
            option_butcher_create(True, 1, 2, 100, item_id_0, 10, 11, 13),
        ),
        3 << 15,
        [
            (10, 35783, 150),
            (12, 30720, 80),
        ]
    )


@vampytest._(vampytest.call_from(_iter_options()).named_first().returning_last())
def test__butcher_estimate_loot_chance_and_amounts(options, multiplier):
    """
    Tests whether ``butcher_estimate_loot_chance_and_amounts`` works as intended.
    
    Parameters
    ----------
    options : ``None | tuple<OptionButcher>``
        Options for butchering.
    
    multiplier : `int`
        Chance multiplier of the user.
    
    Returns
    -------
    output : `list<(int, int, int)>`
    """
    output = butcher_estimate_loot_chance_and_amounts(options, multiplier)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, tuple)
        vampytest.assert_eq(len(element), 3)
        item_id, chance, amount = element
        vampytest.assert_instance(item_id, int)
        vampytest.assert_instance(chance, int)
        vampytest.assert_instance(amount, int)
    
    return output
