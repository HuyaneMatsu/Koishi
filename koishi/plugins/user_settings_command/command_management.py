__all__ = ()

from hata import Permission

from ...bot_utils.constants import GUILD__SUPPORT
from ...bots import MAIN_CLIENT

from .parameters import (
    PARAMETER_BIT_NEW, PARAMETER_FEATURE_TYPE, PARAMETER_NOTIFICATION_TYPE, PARAMETER_PREFERRED_CLIENT_NAME,
    PARAMETER_USER_SETTINGS_PREFERRED_IMAGE_SOURCE, PARAMETER_PREFERRED_TOUHOU_CHARACTER_ADD,
    PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_OTHER, PARAMETER_WHOM
)
from .shared import (
    command_feature_settings_change_shared, command_list_shared, command_notification_acknowledgements_reset_shared,
    command_notification_settings_change_shared, command_preferred_client_set_shared,
    command_preferred_image_source_set_shared, command_preferred_touhou_character_add_or_remove_shared
)


COMMAND = MAIN_CLIENT.interactions(
    None,
    description = 'Manage others\' user settings.',
    guild = GUILD__SUPPORT,
    name = 'user-settings-management',
    required_permissions = Permission().update_by_keys(administrator = True),
)


@COMMAND.interactions(name = 'list')
async def command_list(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
):
    """
    Lists the user settings of the selected user.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_list_shared(client, interaction_event, user, True)


@COMMAND.interactions(name = 'feature-settings-change')
async def command_feature_settings_change(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    feature_type : PARAMETER_FEATURE_TYPE,
    new : PARAMETER_BIT_NEW,
):
    """
    SetS feature setting.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    feature_type : `int`
    new : `bool`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_feature_settings_change_shared(client, interaction_event, user, feature_type, new)


@COMMAND.interactions(name = 'notification-settings-change')
async def command_notification_settings_change(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    notification_type : PARAMETER_NOTIFICATION_TYPE,
    new : PARAMETER_BIT_NEW,
):
    """
    Sets notification setting.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    notification_type : `int`
    new : `bool`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_notification_settings_change_shared(client, interaction_event, user, notification_type, new)


@COMMAND.interactions(name = 'notification-acknowledgements-re')
async def command_notification_acknowledgements_reset(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
):
    """
    Resets notification acknowledgements.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_notification_acknowledgements_reset_shared(client, interaction_event, user)


@COMMAND.interactions(name = 'preferred-client-set')
async def command_preferred_client_set(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    client_name : PARAMETER_PREFERRED_CLIENT_NAME,
):
    """
    Sets preferred client.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    client_name : `str`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_preferred_client_set_shared(client, interaction_event, user, client_name)


@COMMAND.interactions(name = 'preferred-image-source-set')
async def command_preferred_image_source_set(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    new : PARAMETER_USER_SETTINGS_PREFERRED_IMAGE_SOURCE,
):
    """
    Sets preferred image source.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    new : `int`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_preferred_image_source_set_shared(client, interaction_event, user, new)


SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE = COMMAND.interactions(
    None,
    name = 'preferred-touhou-character',
)


@SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE.interactions(name = 'add')
async def command_touhou_character_preference_add(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    name : PARAMETER_PREFERRED_TOUHOU_CHARACTER_ADD,
):
    """
    Add touhou character to preference.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    name : `str`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_preferred_touhou_character_add_or_remove_shared(client, interaction_event, user, True, name)


@SUB_COMMAND_TOUHOU_CHARACTER_PREFERENCE.interactions(name = 'remove')
async def command_touhou_character_preference_remove(
    client,
    interaction_event,
    user : PARAMETER_WHOM,
    name : PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_OTHER,
):
    """
    Remove touhou character to preference.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    user : ``ClientUserBase``
    name : `str`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    await command_preferred_touhou_character_add_or_remove_shared(client, interaction_event, user, False, name)
