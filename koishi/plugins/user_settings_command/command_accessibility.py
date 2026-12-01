__all__ = ()

from ...bots import FEATURE_CLIENTS

from .parameters import (
    PARAMETER_BIT_NEW, PARAMETER_NOTIFICATION_TYPE, PARAMETER_PREFERRED_CLIENT_NAME,
    PARAMETER_PREFERRED_TOUHOU_CHARACTER_ADD, PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_SELF,
    PARAMETER_USER_SETTINGS_PREFERRED_IMAGE_SOURCE
)
from .shared import (
    command_list_shared, command_notification_acknowledgements_reset_shared,
    command_notification_settings_change_shared, command_preferred_client_set_shared,
    command_preferred_image_source_set_shared, command_preferred_touhou_character_add_or_remove_shared
)


COMMAND = FEATURE_CLIENTS.interactions(
    None,
    description = 'Manage your preferences.',
    integration_types = ['guild_install', 'user_install'],
    is_global = True,
    name = 'accessibility',
)


@COMMAND.interactions(name = 'list')
async def command_list(
    client,
    interaction_event,
):
    """
    Lists the user settings of the selected user.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    """
    await command_list_shared(client, interaction_event, interaction_event.user, False)


@COMMAND.interactions(name = 'notification-settings-change')
async def command_notification_settings_change(
    client,
    interaction_event,
    notification_type : PARAMETER_NOTIFICATION_TYPE,
    new : PARAMETER_BIT_NEW,
):
    """
    Sets notification setting.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    notification_type : `int`
    new : `bool`
    """
    await command_notification_settings_change_shared(
        client, interaction_event, interaction_event.user, notification_type, new
    )


@COMMAND.interactions(name = 'notification-acknowledgements-re')
async def command_notification_acknowledgements_reset(
    client,
    interaction_event,
):
    """
    Resets notification acknowledgements.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    """
    await command_notification_acknowledgements_reset_shared(client, interaction_event, interaction_event.user)


@COMMAND.interactions(name = 'preferred-client-set')
async def command_preferred_client_set(
    client,
    interaction_event,
    client_name : PARAMETER_PREFERRED_CLIENT_NAME,
):
    """
    Sets preferred client.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    client_name : `str`
    """
    await command_preferred_client_set_shared(client, interaction_event, interaction_event.user, client_name)


@COMMAND.interactions(name = 'preferred-image-source-set')
async def command_preferred_image_source_set(
    client,
    interaction_event,
    new : PARAMETER_USER_SETTINGS_PREFERRED_IMAGE_SOURCE,
):
    """
    Sets preferred image source.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    new : `int`
    """
    await command_preferred_image_source_set_shared(client, interaction_event, interaction_event.user, new)


SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE = COMMAND.interactions(
    None,
    name = 'preferred-touhou-character',
)


@SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE.interactions(name = 'add')
async def command_touhou_character_preference_add(
    client,
    interaction_event,
    name : PARAMETER_PREFERRED_TOUHOU_CHARACTER_ADD,
):
    """
    Add touhou character to preference.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    name : `str`
    """
    await command_preferred_touhou_character_add_or_remove_shared(
        client, interaction_event, interaction_event.user, True, name
    )


@SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE.interactions(name = 'remove')
async def command_touhou_character_preference_remove(
    client,
    interaction_event,
    name : PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_SELF,
):
    """
    Remove touhou character to preference.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    name : `str`
    """
    await command_preferred_touhou_character_add_or_remove_shared(
        client, interaction_event, interaction_event.user, False, name
    )
