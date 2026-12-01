__all__ = ()

from math import floor, inf, isnan as is_nan

from hata import ClientUserBase
from hata.ext.slash import P

from ...bot_utils.utils import send_embed_to
from ...bots import FEATURE_CLIENTS

from ..gift_common import can_gift, identify_targeted_user, produce_gift_requirements_unsatisfied_error_message
from ..relationships_core import autocomplete_relationship_extended_user_name
from ..user_balance import (
    user_balance_accumulate_allocated_balance, user_balance_get, user_balance_modify_balance_by, user_balance_save
)
from ..user_settings_core import (
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT, preferred_client_get_for_user, user_settings_get,
    user_settings_modify_notification_acknowledgement_flags, user_settings_save
)

from .component_building import build_notification_components, build_success_components


@FEATURE_CLIENTS.interactions(
    integration_types = ['guild_install', 'user_install'],
    is_global = True,
)
async def gift(
    client,
    interaction_event,
    amount: ('expression', 'How much do u love them?'),
    target_related_name : P(
        str,
        'Buy relationship slot for someone related',
        'related',
        autocomplete = autocomplete_relationship_extended_user_name,
    ) = None,
    target_user : (
        ClientUserBase,
        'Buy waifu slot for someone else?',
        'someone-else',
    ) = None,
    message: P('str', 'Optional message to send with the gift.', max_length = 1000) = None,
):
    """
    Gifts hearts to the chosen by your heart.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client who received the event.
    
    interaction_event : ``InteractionEvent``
        The received event.
    
    amount : `float | int`
        The amount of hearts to gift.
    
    target_related_name : `None | str` = `None`, Optional
        The targeted related user's name.
    
    target_user : `None | ClientUserBase` = `None`, Optional
        The targeted user.
    
    message : `None | str` = `None`, Optional
        Additional message to send.
    """
    if isinstance(amount, int):
        gift_all = False
    
    else:
        if is_nan(amount):
            gift_all = False
            amount = 0
                
        elif amount == inf:
            gift_all = True
            amount = 0
        
        elif amount == -inf:
            gift_all = False
            amount = 0
        
        else:
            gift_all = False
            amount = floor(amount)
    
    await client.interaction_application_command_acknowledge(
        interaction_event,
        False,
        show_for_invoking_user_only = True,
    )
    
    while True:
        source_user = interaction_event.user
        
        target_user_and_relationship_to_deepen = await identify_targeted_user(
            source_user, target_related_name, target_user, interaction_event.guild_id
        )
        if target_user_and_relationship_to_deepen is None:
            error_message = 'Could not match anyone.'
            break
        
        target_user, relationship_to_deepen = target_user_and_relationship_to_deepen
        
        if not can_gift(source_user, relationship_to_deepen):
            error_message =''.join([*produce_gift_requirements_unsatisfied_error_message()])
            break
        
        if target_user is None:
            error_message = 'Please select a target user to gift to.'
            break
        
        if source_user is target_user:
            error_message = 'You cannot gift hearts to yourself, my little lonely potato.'
            break
        
        if (not gift_all) and (amount <= 0):
            error_message = 'Cannot gift non-positive amount of hearts. >:3'
            break
        
        source_user_balance = await user_balance_get(source_user.id)
        
        source_balance =  source_user_balance.balance
        source_allocated = user_balance_accumulate_allocated_balance(source_user_balance)
        
        if source_balance - source_allocated <= 0:
            if source_balance > 0:
                error_message = 'Like a flower...\nWhithering to the dust.'
            else:
                error_message = 'You do not have any hearts to gift.'
            break
        
        target_user_balance = await user_balance_get(target_user.id)
        target_balance = target_user_balance.balance
        
        source_available_balance = source_balance - source_allocated
        if gift_all:
            amount = source_available_balance
        else:
            amount = min(source_available_balance, amount)
        
        user_balance_modify_balance_by(source_user_balance, -amount)
        await user_balance_save(source_user_balance)
        
        user_balance_modify_balance_by(target_user_balance, amount)
        await user_balance_save(target_user_balance)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _')
        await client.interaction_response_message_delete(interaction_event)
        
        await client.interaction_followup_message_create(
            interaction_event,
            components = build_success_components(
                source_balance, target_balance, amount, target_user, interaction_event.guild_id, message
            ),
        )
        
        if (not target_user.bot):
            target_user_settings = await user_settings_get(target_user.id)
            if (target_user_settings.notification_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT) & 1:
                add_disable_notifications_button = (
                    not ((target_user_settings.notification_acknowledgement_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT) & 1)
                )
                await send_embed_to(
                    preferred_client_get_for_user(target_user, target_user_settings.preferred_client_id, client),
                    target_user.id,
                    None,
                    build_notification_components(
                        target_balance,
                        amount,
                        source_user,
                        interaction_event.guild_id,
                        message,
                        add_disable_notifications_button,
                    ),
                )
                if add_disable_notifications_button:
                    user_settings_modify_notification_acknowledgement_flags(
                        target_user_settings,
                        (
                            target_user_settings.notification_acknowledgement_flags |
                            (1 << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT)
                        )
                    )
                    await user_settings_save(target_user_settings)
        return
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )
