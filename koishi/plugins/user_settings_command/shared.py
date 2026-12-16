__all__ = ()

from hata import CLIENTS, InteractionType

from ...plugins_system.touhou_core_v2 import (
    get_touhou_character_like, get_touhou_character_like_from, touhou_character_id_listing_resolves
)

from ..user_settings_core import (
    USER_SETTINGS_FEATURE_FLAG_PAIRS, USER_SETTINGS_NOTIFICATION_FLAG_PAIRS,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS,
    USER_SETTINGS_PREFERRED_TOUHOU_CHARACTER_LISTING_LENGTH_UPPER_THRESHOLD,
    user_settings_add_preferred_touhou_character_id, user_settings_get, user_settings_modify_feature_flags,
    user_settings_modify_notification_acknowledgement_flags, user_settings_modify_notification_flags,
    user_settings_modify_preferred_client_id, user_settings_modify_preferred_image_source,
    user_settings_notification_flags_adventure_recovery_over_hook_get, preferred_touhou_character_id_listing_data_iter,
    user_settings_remove_preferred_touhou_character_id, user_settings_save
)

from .component_building import build_user_settings_components
from .content_building import (
    produce_flag_bit_modify_description, produce_preferred_client_modify_description,
    produce_preferred_image_source_modify_description, produce_touhou_character_preference_add_description,
    produce_touhou_character_preference_add_limit_description
)
from .helpers import get_user_settings_preferred_client


async def command_list_shared(client, interaction_event, user, allow_feature_flags):
    """
    Shared part of the preference listing commands.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    allow_feature_flags : `bool`
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
    )
    user_settings = await user_settings_get(user.id)
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_user_settings_components(user_settings, interaction_event.guild_id, allow_feature_flags),
    )


async def command_notification_settings_change_shared(client, interaction_event, user, flag_shift, new):
    """
    Shared part of the notification settings changing commands.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    flag_shift : `int`
    new : `bool`
    """
    component_interaction = interaction_event.type is InteractionType.message_component
    
    if component_interaction:
        await client.interaction_component_acknowledge(
            interaction_event,
        )
    else:
        await client.interaction_application_command_acknowledge(
            interaction_event,
            show_for_invoking_user_only = True,
        )
    
    while True:
        user_settings = await user_settings_get(user.id)
        
        for shift, name in USER_SETTINGS_NOTIFICATION_FLAG_PAIRS:
            if shift == flag_shift:
                break
        else:
            error_message = 'Unknown notification settings option.'
            break
        
        notification_flags_previous = user_settings.notification_flags
        notification_flags_new = (notification_flags_previous & ~(1 << flag_shift)) | (new << flag_shift)
        user_settings_modify_notification_flags(user_settings, notification_flags_new)
        user_settings_modify_notification_acknowledgement_flags(
            user_settings, user_settings.notification_acknowledgement_flags | (1 << flag_shift)
        )
        await user_settings_save(user_settings)
        
        if flag_shift == USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER:
            hook = user_settings_notification_flags_adventure_recovery_over_hook_get()
            if (hook is not None):
                hook(user_settings, new)
        
        response_content = ''.join([*produce_flag_bit_modify_description(
            name,
            (notification_flags_previous >> flag_shift) & 1,
            new
        )])
        
        if not component_interaction:
            await client.interaction_response_message_edit(interaction_event, '-# _ _')
            await client.interaction_response_message_delete(interaction_event)
        
        await client.interaction_followup_message_create(
            interaction_event,
            content = response_content,
        )
        return
    
    if component_interaction:
        await client.interaction_followup_message_create(
            interaction_event,
            content = error_message,
            show_for_invoking_user_only = True,
        )
    else:
        await client.interaction_response_message_edit(
            interaction_event,
            content = error_message,
        )


async def command_notification_acknowledgements_reset_shared(client, interaction_event, user):
    """
    Shared part of the notification settings changing commands.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
    )
    
    user_settings = await user_settings_get(user.id)
    
    user_settings_modify_notification_acknowledgement_flags(user_settings, 0)
    await user_settings_save(user_settings)
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = 'Notification acknowledgments have been reset.',
    )


async def command_feature_settings_change_shared(client, interaction_event, user, flag_shift, new):
    """
    Shared part of the notification settings changing commands.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    flag_shift : `int`
    new : `bool`
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
    )
    
    while True:
        user_settings = await user_settings_get(user.id)
        
        for shift, name in USER_SETTINGS_FEATURE_FLAG_PAIRS:
            if shift == flag_shift:
                break
        else:
            error_message = 'Unknown notification settings option.'
            break
        
        notification_flags_previous = user_settings.notification_flags
        notification_flags_new = (notification_flags_previous & ~(1 << flag_shift)) | (new << flag_shift)
        user_settings_modify_feature_flags(user_settings, notification_flags_new)
        await user_settings_save(user_settings)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _')
        await client.interaction_response_message_delete(interaction_event)
        await client.interaction_followup_message_create(
            interaction_event,
            content = ''.join([*produce_flag_bit_modify_description(
                name, 
                (notification_flags_previous >> flag_shift) & 1,
                new,
            )]),
        )
        return
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


async def command_preferred_client_set_shared(client, interaction_event, user, client_name):
    """
    Shared part of the preferred client set command.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    client_name : `str`
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
    )
    
    while True:
        user_settings = await user_settings_get(user.id)
        
        hit, new_preferred_client = get_user_settings_preferred_client(interaction_event, client_name)
        if not hit:
            error_message = 'Could not identify client.'
            break
        
        previous_preferred_client_id = user_settings.preferred_client_id
        user_settings_modify_preferred_client_id(
            user_settings,
            (0 if new_preferred_client is None else new_preferred_client.id),
        )
        await user_settings_save(user_settings)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _')
        await client.interaction_response_message_delete(interaction_event)
        await client.interaction_followup_message_create(
            interaction_event,
            content = ''.join([*produce_preferred_client_modify_description(
                CLIENTS.get(previous_preferred_client_id, None), new_preferred_client, interaction_event.guild_id
            )])
        )
        return
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


async def command_preferred_image_source_set_shared(client, interaction_event, user, new):
    """
    Shared part of the preferred image source set command.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    new : `int`
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
    )
    
    while True:
        user_settings = await user_settings_get(user.id)
        
        for value, name in USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS:
            if value == new:
                break
        else:
            error_message = 'Could not identify image source.'
            break
        
        previous = user_settings.preferred_image_source
        user_settings_modify_preferred_image_source(user_settings, new)
        await user_settings_save(user_settings)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _')
        await client.interaction_response_message_delete(interaction_event)
        await client.interaction_followup_message_create(
            interaction_event,
            content = ''.join([*produce_preferred_image_source_modify_description(previous, new)])
        )
        return
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


async def command_preferred_touhou_character_add_or_remove_shared(client, interaction_event, user, do_add, name):
    """
    Shared part of the preferred touhou character add / remove commands.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    do_add : `bool`
    name : str`
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
    )
    
    while True:
        user_settings = await user_settings_get(user.id)
        preferred_touhou_character_id_listing_data_previous = user_settings.preferred_touhou_character_id_listing_data
        
        if do_add and (preferred_touhou_character_id_listing_data_previous is not None):
            length = len(preferred_touhou_character_id_listing_data_previous) >> 3
            if (length >= USER_SETTINGS_PREFERRED_TOUHOU_CHARACTER_LISTING_LENGTH_UPPER_THRESHOLD):
                error_message = ''.join([*produce_touhou_character_preference_add_limit_description(length)])
                break
        
        if do_add:
            touhou_character = get_touhou_character_like(name)
        else:
            if preferred_touhou_character_id_listing_data_previous is None:
                touhou_character_listing = None
            else:
                touhou_character_listing = touhou_character_id_listing_resolves([*
                    preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data_previous)
                ])
            if touhou_character_listing is None:
                touhou_character = None
            else:
                touhou_character = get_touhou_character_like_from(name, touhou_character_listing)
        
        if (touhou_character is None):
            error_message = 'Could not identify character.'
            break
        
        (
            user_settings_add_preferred_touhou_character_id
            if do_add else
            user_settings_remove_preferred_touhou_character_id
        )(user_settings, touhou_character.id)
        await user_settings_save(user_settings)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _')
        await client.interaction_response_message_delete(interaction_event)
        await client.interaction_followup_message_create(
            interaction_event,
            content = ''.join([*produce_touhou_character_preference_add_description(
                preferred_touhou_character_id_listing_data_previous,
                user_settings.preferred_touhou_character_id_listing_data
            )])
        )
        return
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )
