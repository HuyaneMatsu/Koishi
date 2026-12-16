__all__ = (
    'UserSettings', 'user_settings_create', 'user_settings_create_with_specification',
    'user_settings_add_preferred_touhou_character_id', 'user_settings_modify_feature_flags',
    'user_settings_modify_notification_acknowledgement_flags', 'user_settings_modify_notification_flags',
    'user_settings_modify_preferred_client_id', 'user_settings_modify_preferred_image_source',
    'user_settings_remove_preferred_touhou_character_id', 'user_settings_set_inventory_configuration'
)

from scarletio import RichType

from .constants import (
    USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE, USER_SETTINGS_FEATURE_FLAG_DEFAULT,
    USER_SETTINGS_FEATURE_FLAG_DEFAULT_MARKET_PLACE_INBOX, USER_SETTINGS_FEATURE_FLAG_SHIFT_MARKET_PLACE_INBOX,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_ACTION,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_RECOVERY_OVER,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_BY_WAIFU, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_REMINDER,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_GIFT,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_MARKET_PLACE_ITEM_FINALISATION,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_PROPOSAL, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_VOTE,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_ACTION,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_MARKET_PLACE_ITEM_FINALISATION,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_PROPOSAL, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE
)
from .helpers import (
    inventory_configuration_data_build, inventory_configuration_data_iter,
    preferred_touhou_character_id_listing_data_build, preferred_touhou_character_id_listing_data_iter
)


USER_SETTINGS_MODIFICATION_MASK_FEATURE_FLAGS = 1 << 0
USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_FLAGS = 1 << 1
USER_SETTINGS_MODIFICATION_MASK_PREFERRED_CLIENT_ID = 1 << 2
USER_SETTINGS_MODIFICATION_MASK_USER_SETTINGS_PREFERRED_IMAGE_SOURCE = 1 << 3
USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING = 1 << 4
USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_ACKNOWLEDGEMENT_FLAGS = 1 << 5
USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA = 1 << 6


class UserSettings(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    A user's user settings.
    
    Attributes
    ----------
    entry_id : `int`
        The entry's identifier in the database.
    
    inventory_configuration_data : `None | bytes`
        How the user's inventory is configured.
    
    feature_flags : `int`
        Feature flags describing what features the user has access to.
    
    modification_flags : `int`
        Stores which fields of the user settings were modified.
    
    notification_acknowledgement_flags : `int`
        The acknowledged notifications.
    
    notification_flags : `int`
        Notification flags.
    
    preferred_client_id : `int`
        The client's identifier who should deliver the notifications.
    
    preferred_image_source : `int`
        The image source the user prefers if multiple choices are available.
    
    preferred_touhou_character_id_listing_data : `None | bytes`
        The preferred touhou characters by the user.
    
    user_id : `int`
        The user's identifier.
    """
    __slots__ = (
        '__weakref__', 'entry_id', 'feature_flags', 'inventory_configuration_data', 'modification_flags',
        'notification_acknowledgement_flags', 'notification_flags', 'preferred_client_id', 'preferred_image_source',
        'preferred_touhou_character_id_listing_data', 'user_id'
    )


def user_settings_create(user_id):
    """
    Creates a new user settings with its defaults set.
    
    Parameters
    ----------
    user_id : `int`
        The user's identifier.
    
    Returns
    -------
    user_settings : ``UserSettings``
    """
    user_settings = object.__new__(UserSettings)
    user_settings.entry_id = 0
    user_settings.inventory_configuration_data = None
    user_settings.feature_flags = USER_SETTINGS_FEATURE_FLAG_DEFAULT
    user_settings.modification_flags = 0
    user_settings.notification_acknowledgement_flags = 0
    user_settings.notification_flags = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT
    user_settings.preferred_client_id = 0
    user_settings.preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE
    user_settings.preferred_touhou_character_id_listing_data = None
    user_settings.user_id = user_id
    return user_settings


def user_settings_create_with_specification(
    user_id,
    *,
    feature_market_place_inbox = USER_SETTINGS_FEATURE_FLAG_DEFAULT_MARKET_PLACE_INBOX,
    inventory_configuration = None,
    notification_adventure_action = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_ACTION,
    notification_adventure_recovery_over = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_RECOVERY_OVER,
    notification_daily_by_waifu = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_BY_WAIFU,
    notification_daily_reminder = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_REMINDER,
    notification_gift = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_GIFT,
    notification_market_place_item_finalisation = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_MARKET_PLACE_ITEM_FINALISATION,
    notification_proposal = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_PROPOSAL,
    notification_vote = USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_VOTE,
    preferred_client_id = 0,
    preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE,
    preferred_touhou_character_id_listing = None,
):
    """
    Creates user settings with the given specifications.
    
    Parameters
    ----------
    user_id : `int`
        The user's identifier..
    
    feature_market_place_inbox : `int` = `USER_SETTINGS_FEATURE_FLAG_DEFAULT_MARKET_PLACE_INBOX`
        Whether the user has access to market place inbox.
    
    inventory_configuration : `None | list(<int, int)>` = `None`
        How the user inventory is configured
    
    notification_adventure_action : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_ACTION`
        Whether notification should be delivered for each action of an adventure.
    
    notification_adventure_recovery_over : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_RECOVERY_OVER`
        Whether notification should be delivered when a user's recovered and can engage on a new adventure.
    
    notification_daily_by_waifu : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_BY_WAIFU`
        Whether daily notification should be delivered.
    
    notification_daily_reminder : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_REMINDER`
        Whether the user should get reminder about that they forgot to claim their daily reward.
    
    notification_gift : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_GIFT`
        Whether the user should get gift notifications.
    
    notification_market_place_item_finalisation : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_MARKET_PLACE_ITEM_FINALISATION`
        Whether market place item finalisation should be delivered.
    
    notification_proposal : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_PROPOSAL`
        Whether notification_proposal notification should be delivered.
    
    notification_vote : `int` = `USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_VOTE`
        Whether vote notification should be delivered.
    
    preferred_client_id : `int` = `0`
        The client's identifier who should deliver the notifications.
    
    preferred_image_source : `int` = `USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE`
        The image source the user prefers if multiple choices are available.
    
    preferred_touhou_character_id_listing : `None | list<int>`
        The preferred touhou characters' identifiers.
    
    Returns
    -------
    user_settings : ``UserSettings``
    """
    user_settings = object.__new__(UserSettings)
    user_settings.entry_id = 0
    user_settings.feature_flags = (
         (feature_market_place_inbox << USER_SETTINGS_FEATURE_FLAG_SHIFT_MARKET_PLACE_INBOX)
    )
    user_settings.inventory_configuration_data = (
        None if inventory_configuration is None else inventory_configuration_data_build(inventory_configuration)
    )
    user_settings.modification_flags = 0
    user_settings.notification_acknowledgement_flags = 0
    user_settings.notification_flags = (
        (notification_adventure_recovery_over << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER) |
        (notification_daily_by_waifu << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU) |
        (notification_daily_reminder << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER) |
        (notification_gift << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT) |
        (notification_market_place_item_finalisation << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_MARKET_PLACE_ITEM_FINALISATION) |
        (notification_proposal << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_PROPOSAL) |
        (notification_vote << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE) |
        (notification_adventure_action << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_ACTION)
    )
    user_settings.preferred_client_id = preferred_client_id
    user_settings.preferred_image_source = preferred_image_source
    user_settings.preferred_touhou_character_id_listing_data = (
        None
        if preferred_touhou_character_id_listing is None else
        preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing)
    )
    user_settings.user_id = user_id
    return user_settings


def user_settings_create_from_entry(entry):
    """
    Creates a user settings from the given entry.
    
    Parameters
    ----------
    entry : `sqlalchemy.engine.result.RowProxy`
        The entry to create the instance based on.
    
    Returns
    -------
    user_settings : ``UserSettings``
    """
    user_settings = object.__new__(UserSettings)
    user_settings.entry_id = entry['id']
    user_settings.feature_flags = entry['feature_flags']
    user_settings.inventory_configuration_data = entry['inventory_configuration_data']
    user_settings.modification_flags = 0
    user_settings.notification_acknowledgement_flags = entry['notification_acknowledgement_flags']
    user_settings.notification_flags = entry['notification_flags']
    user_settings.preferred_client_id = entry['preferred_client_id']
    user_settings.preferred_image_source = entry['preferred_image_source']
    user_settings.user_id = entry['user_id']
    user_settings.preferred_touhou_character_id_listing_data = entry['preferred_touhou_character_id_listing_data']
    
    return user_settings


def user_settings_modify_feature_flags(user_settings, feature_flags):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    feature_flags : `int`
    """
    user_settings.feature_flags = feature_flags
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_FEATURE_FLAGS


def user_settings_modify_notification_flags(user_settings, notification_flags):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    notification_flags : `int`
    """
    user_settings.notification_flags = notification_flags
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_FLAGS


def user_settings_modify_notification_acknowledgement_flags(user_settings, notification_acknowledgement_flags):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    notification_acknowledgement_flags : `int`
    """
    user_settings.notification_acknowledgement_flags = notification_acknowledgement_flags
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_ACKNOWLEDGEMENT_FLAGS


def user_settings_modify_preferred_client_id(user_settings, preferred_client_id):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    preferred_client_id : `int`
    """
    user_settings.preferred_client_id = preferred_client_id
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_PREFERRED_CLIENT_ID


def user_settings_modify_preferred_image_source(user_settings, preferred_image_source):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    preferred_image_source : `int`
    """
    user_settings.preferred_image_source = preferred_image_source
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_USER_SETTINGS_PREFERRED_IMAGE_SOURCE


def user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    touhou_character_id : `int`
    """
    preferred_touhou_character_id_listing_data = user_settings.preferred_touhou_character_id_listing_data
    while True:
        if preferred_touhou_character_id_listing_data is None:
            preferred_touhou_character_id_listing = []
        else:
            preferred_touhou_character_id_listing = [*
                preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data
            )]
            if touhou_character_id in preferred_touhou_character_id_listing:
                break
        
        preferred_touhou_character_id_listing.append(touhou_character_id)
        
        user_settings.preferred_touhou_character_id_listing_data = preferred_touhou_character_id_listing_data_build(
            preferred_touhou_character_id_listing
        )
        user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
        break


def user_settings_remove_preferred_touhou_character_id(user_settings, touhou_character_id):
    """
    Modifies the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings`
    touhou_character_id : `int`
    """
    preferred_touhou_character_id_listing_data = user_settings.preferred_touhou_character_id_listing_data
    while True:
        if preferred_touhou_character_id_listing_data is None:
            break
        
        preferred_touhou_character_id_listing = [*
            preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data
        )]
        try:
            preferred_touhou_character_id_listing.remove(touhou_character_id)
        except ValueError:
            break
        
        user_settings.preferred_touhou_character_id_listing_data = preferred_touhou_character_id_listing_data_build(
            preferred_touhou_character_id_listing
        )
        user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
        break


def user_settings_set_inventory_configuration(user_settings, configuration_identifier, configuration_value):
    """
    Sets inventory configuration
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    configuration_identifier : `int`
    configuration_value : `int`
    """
    configuration = [*inventory_configuration_data_iter(user_settings.inventory_configuration_data)]
    
    for index in range(len(configuration)):
        if configuration[index][0] == configuration_identifier:
            if not configuration_value:
                del configuration[index]
            else:
                configuration[index] = (configuration_identifier, configuration_value)
            break
    else:
        if configuration_value:
            configuration.append((configuration_identifier, configuration_value))
    

    user_settings.inventory_configuration_data = inventory_configuration_data_build(configuration)
    user_settings.modification_flags |= USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA


def user_settings_collect_modifications(user_settings):
    """
    Collects the modifications done to the user settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    
    Returns
    -------
    modifications : `None | dict<str, object>`
    """
    modification_flags = user_settings.modification_flags
    if not modification_flags:
        return None
    
    user_settings.modification_flags = 0
    
    modifications = {}
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_FEATURE_FLAGS:
        modifications['feature_flags'] = user_settings.feature_flags
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_ACKNOWLEDGEMENT_FLAGS:
        modifications['notification_acknowledgement_flags'] = user_settings.notification_acknowledgement_flags
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_FLAGS:
        modifications['notification_flags'] = user_settings.notification_flags
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_CLIENT_ID:
        modifications['preferred_client_id'] = user_settings.preferred_client_id
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_USER_SETTINGS_PREFERRED_IMAGE_SOURCE:
        modifications['preferred_image_source'] = user_settings.preferred_image_source
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING:
        modifications['preferred_touhou_character_id_listing_data'] = user_settings.preferred_touhou_character_id_listing_data
    
    if modification_flags & USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA:
        modifications['inventory_configuration_data'] = user_settings.inventory_configuration_data
    
    return modifications
