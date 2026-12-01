__all__ = ()

from hata import DiscordException, ERROR_CODES
from hata.ext.slash import P

from ...bots import FEATURE_CLIENTS
from ...bot_utils.multi_client_utils import has_client_message_create_permissions
from ...plugins_system.touhou_core_v2 import (
    TOUHOU_CHARACTER_DATA_BASE, auto_complete_touhou_character_name, get_touhou_character_like
)

from ..touhou_core_imaging import TouhouHandlerKey

from .constants import EXTRA_PERMISSIONS
from .custom_ids import CUSTOM_ID_TOUHOU_CHARACTER_PATTERN
from .component_building import build_touhou_character_components, produce_no_match_description


@FEATURE_CLIENTS.interactions(
    integration_types = ['guild_install', 'user_install'],
    is_global = True,
)
async def touhou_character(
    client,
    interaction_event,
    name: P('str', 'Who\'s?', autocomplete = auto_complete_touhou_character_name),
):
    """
    Shows you the given Touhou character's portrait.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    name : `str`
    """
    while True:
        if not name:
            error_message = 'Empty name was given.'
            break
        
        touhou_character = get_touhou_character_like(name)
        if (touhou_character is None):
            error_message = ''.join([*produce_no_match_description(name)])
            break
        
        handler = TouhouHandlerKey(touhou_character, solo = True).get_handler()
        
        cg_get_image = handler.cg_get_image()
        try:
            image_detail = await cg_get_image.asend(None)
            if image_detail is None:
                await client.interaction_application_command_acknowledge(
                    interaction_event,
                    False,
                    show_for_invoking_user_only = True,
                )
                image_detail = await cg_get_image.asend(None)
        
        except StopAsyncIteration:
            image_detail = None
        
        finally:
            cg_get_image.aclose().close()
        
        if image_detail is None:
            error_message = 'Could not get any images, please try again later.'
            break
        
        components = build_touhou_character_components(interaction_event.user_id, touhou_character, image_detail)
        
        if interaction_event.is_unanswered():
            await client.interaction_response_message_create(
                interaction_event,
                components = components,
            )
        else:
            await client.interaction_response_message_edit(interaction_event, '-# _ _')
            await client.interaction_response_message_delete(interaction_event)
            
            await client.interaction_followup_message_create(
                interaction_event,
                components = components,
            )
        return
    
    
    if interaction_event.is_unanswered():
        await client.interaction_response_message_create(
            interaction_event,
            content = error_message,
            show_for_invoking_user_only = True,
        )
    else:
        await client.interaction_response_message_edit(
            interaction_event,
            content = error_message,
        )


@FEATURE_CLIENTS.interactions(custom_id = CUSTOM_ID_TOUHOU_CHARACTER_PATTERN)
async def handle_touhou_character_new_interaction(
    client,
    interaction_event,
    user_id,
    touhou_character_id,
):
    """
    Handles a new touhou character component interaction.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    touhou_character_id : `str`
    """
    try:
        user_id = int(user_id, 16)
        touhou_character_id = int(touhou_character_id, 16)
    except ValueError:
        return
    
    if interaction_event.user_id != user_id:
        return
    
    try:
        touhou_character = TOUHOU_CHARACTER_DATA_BASE.entries[touhou_character_id]
    except KeyError:
        return
    
    while True:
        handler = TouhouHandlerKey(touhou_character, solo = True).get_handler()
        cg_get_image = handler.cg_get_image()
        
        try:
            image_detail = await cg_get_image.asend(None)
            if (image_detail is None):
                await client.interaction_component_acknowledge(interaction_event, False)
                image_detail = await cg_get_image.asend(None)
        
        except StopAsyncIteration:
            image_detail = None
        
        finally:
            cg_get_image.aclose().close()
        
        if image_detail is None:
            error_message = 'Could not get any images, please try again later.'
            break
        
        components = build_touhou_character_components(interaction_event.user_id, touhou_character, image_detail)
        
        # Try respond with interaction.
        
        if interaction_event.is_unanswered():
            function = type(client).interaction_component_message_edit
        else:
            function = type(client).interaction_response_message_edit
        
        try:
            await function(
                client,
                interaction_event,
                components = components,
            )
        except GeneratorExit:
            raise
        
        except ConnectionError:
            retry_with_message_create = False
        
        except DiscordException as exception:
            if exception.status >= 500:
                retry_with_message_create = False
            else:
                exception_code = exception.code
                if exception_code in (
                    ERROR_CODES.cannot_message_user_0,
                    ERROR_CODES.cannot_message_user_1, # Perhaps the user blocked the bot and used it (in a dm ofc)?
                    ERROR_CODES.missing_permissions, # Perhaps the client is unlinked or removed in the meanwhile?
                ):
                    retry_with_message_create = False
                
                elif exception_code == ERROR_CODES.unknown_interaction:
                    retry_with_message_create = True
                
                else:
                    raise
        else:
            retry_with_message_create = False
        
        if not retry_with_message_create:
            return
        
        # Retry with message edit.
        if not has_client_message_create_permissions(interaction_event.channel, client, EXTRA_PERMISSIONS):
            return
        
        try:
            await client.message_edit(
                interaction_event.message,
                components = components,
            )
        except GeneratorExit:
            raise
        
        except ConnectionError:
            pass
        
        except DiscordException as exception:
            if (
                (exception.status < 500) and
                (
                    exception.code not in (
                        ERROR_CODES.unknown_message, # message deleted
                        ERROR_CODES.unknown_channel, # message's channel deleted
                        ERROR_CODES.missing_access, # client removed
                        ERROR_CODES.missing_permissions, # permissions changed meanwhile
                    )
                )
            ):
                raise
        return
    
    if interaction_event.is_unanswered():
        await client.interaction_component_acknowledge(interaction_event, True)
    
    await client.interaction_followup_message_create(
        interaction_event,
        content = error_message,
    )
