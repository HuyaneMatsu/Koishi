import vampytest
from hata import ButtonStyle, Component, create_button, create_row, create_text_display

from config import FLANDRE_ID

from ....bot_utils.constants import EMOJI__HEART_CURRENCY

from ...item_core import ITEM_ID_PEACH, get_item_nullable

from ..component_building import build_notification_components


def _iter_options():
    item_peach = get_item_nullable(ITEM_ID_PEACH)
    assert item_peach is not None
    
    user_id_0 = 202605090000
    user_id_1 = 202605090001
    
    yield (
        0,
        user_id_0,
        230,
        user_id_1,
        user_id_0,
        item_peach.id,
        5,
        0,
        1000,
        0,
        [
            create_text_display(
                f'Hey mister, you purchased {5} {item_peach.emoji} '
                f'{item_peach.name} ({5 * item_peach.weight / 1000:.02f} kg) for 1000 {EMOJI__HEART_CURRENCY}.'
            ),
            create_row(
                create_button(
                    'Claim',
                    custom_id = f'market_place.inbox.claim_one.{user_id_0:x}.{0:x}.{9:x}.{230:x}.{1:x}',
                    style = ButtonStyle.green,
                ),
            ),
        ],
    )
    
    yield (
        FLANDRE_ID,
        user_id_0,
        230,
        user_id_1,
        user_id_0,
        item_peach.id,
        5,
        0,
        1000,
        1,
        [
            create_text_display(
                f'Nee-sama, you purchased {5} {item_peach.emoji} '
                f'{item_peach.name} ({5 * item_peach.weight / 1000:.02f} kg) for 1000 {EMOJI__HEART_CURRENCY}.'
            ),
            create_row(
                create_button(
                    'Claim',
                    custom_id = f'market_place.inbox.claim_one.{user_id_0:x}.{0:x}.{9:x}.{230:x}.{1:x}',
                    style = ButtonStyle.green,
                ),
                create_button(
                    'Go back to your basement!!',
                    custom_id = 'user_settings.notification_flags.change.4.0',
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_notification_components(
    preferred_client_id,
    user_id,
    entry_id,
    seller_user_id,
    purchaser_user_id,
    item_id,
    item_amount,
    seller_balance_amount,
    purchaser_balance_amount,
    add_disable_notifications_button,
):
    output = build_notification_components(
        preferred_client_id,
        user_id,
        entry_id,
        seller_user_id,
        purchaser_user_id,
        item_id,
        item_amount,
        seller_balance_amount,
        purchaser_balance_amount,
        add_disable_notifications_button,
    )
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    
    return output
